import json
import os
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv


class StreetLightBlockchain:
    def __init__(self, base_dir=None):
        self.base_dir = Path(base_dir or Path(__file__).resolve().parent.parent)
        load_dotenv(self.base_dir / ".env")
        self.abi_path = self.base_dir / "blockchain" / "contract_abi.json"
        self.provider_url = os.environ.get("GANACHE_PROVIDER_URL", "http://127.0.0.1:7545")
        self.contract_address = os.environ.get("GANACHE_CONTRACT_ADDRESS", "").strip()
        self.private_key = os.environ.get("GANACHE_PRIVATE_KEY", "").strip()
        self.account_address = os.environ.get("GANACHE_ACCOUNT_ADDRESS", "").strip()
        self.chain_id = int(os.environ.get("GANACHE_CHAIN_ID", "1337"))
        self.web3 = None
        self.contract = None
        self.enabled = False
        self.message = "Blockchain not configured"
        self.local_logs = []
        self._bootstrap()

    def _bootstrap(self):
        try:
            from web3 import Web3
        except Exception as exc:
            self.message = f"web3 unavailable: {exc}"
            return

        if not self.abi_path.exists():
            self.message = "Contract ABI not found"
            return

        if not self.contract_address or not self.private_key:
            self.message = "Ganache credentials not configured"
            return

        provider = Web3.HTTPProvider(self.provider_url, request_kwargs={"timeout": 5})
        web3 = Web3(provider)
        if not web3.is_connected():
            self.message = f"Unable to connect to Ganache at {self.provider_url}"
            return

        with self.abi_path.open("r", encoding="utf-8") as file_handle:
            abi = json.load(file_handle)

        contract = web3.eth.contract(
            address=web3.to_checksum_address(self.contract_address),
            abi=abi,
        )

        if not self.account_address:
            self.account_address = web3.eth.account.from_key(self.private_key).address

        self.web3 = web3
        self.contract = contract
        self.enabled = True
        self.message = f"Connected to Ganache at {self.provider_url}"

    def _append_local_log(self, entry):
        self.local_logs.insert(0, entry)
        self.local_logs = self.local_logs[:50]

    def record_status(self, pole_id, status, repair_log):
        timestamp = int(datetime.now(timezone.utc).timestamp())
        entry = {
            "pole_id": pole_id,
            "status": status,
            "timestamp": timestamp,
            "timestamp_readable": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            "repair_log": repair_log,
            "mode": "local",
            "tx_hash": None,
        }

        self._append_local_log(entry)

        if not self.enabled:
            return {
                "success": True,
                "mode": "local",
                "message": self.message,
                "entry": entry,
            }

        try:
            nonce = self.web3.eth.get_transaction_count(self.account_address)
            tx = self.contract.functions.updateStatus(
                pole_id,
                status,
                repair_log,
            ).build_transaction({
                "from": self.account_address,
                "nonce": nonce,
                "gas": 300000,
                "gasPrice": self.web3.eth.gas_price,
                "chainId": self.chain_id,
            })

            signed_tx = self.web3.eth.account.sign_transaction(tx, private_key=self.private_key)
            tx_hash = self.web3.eth.send_raw_transaction(signed_tx.raw_transaction)
            receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)

            entry["mode"] = "chain"
            entry["tx_hash"] = tx_hash.hex()

            return {
                "success": True,
                "mode": "chain",
                "message": "Status stored on blockchain",
                "tx_hash": tx_hash.hex(),
                "block_number": receipt.blockNumber,
                "entry": entry,
            }
        except Exception as exc:
            return {
                "success": False,
                "mode": "fallback",
                "message": f"Blockchain write failed: {exc}",
                "entry": entry,
            }

    def get_recent_logs(self, limit=10):
        if not self.enabled:
            return self.local_logs[:limit]

        try:
            count = self.contract.functions.getLogCount().call()
            logs = []
            start_index = max(0, count - limit)

            for index in range(count - 1, start_index - 1, -1):
                pole_id, status, timestamp, repair_log = self.contract.functions.getLog(index).call()
                logs.append({
                    "pole_id": pole_id,
                    "status": status,
                    "timestamp": int(timestamp),
                    "timestamp_readable": datetime.fromtimestamp(int(timestamp), tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
                    "repair_log": repair_log,
                    "mode": "chain",
                    "tx_hash": None,
                })

            return logs
        except Exception:
            return self.local_logs[:limit]

    def get_status_summary(self):
        recent_logs = self.get_recent_logs(limit=1)
        latest_log = recent_logs[0] if recent_logs else None

        return {
            "connected": self.enabled,
            "mode": "chain" if self.enabled else "local",
            "message": self.message,
            "provider_url": self.provider_url,
            "contract_address": self.contract_address or "Not configured",
            "account_address": self.account_address or "Not configured",
            "chain_id": self.chain_id,
            "log_count": len(self.local_logs) if not self.enabled else self._chain_log_count(),
            "latest_log": latest_log,
        }

    def _chain_log_count(self):
        try:
            return int(self.contract.functions.getLogCount().call())
        except Exception:
            return len(self.local_logs)