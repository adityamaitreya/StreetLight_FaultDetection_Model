# Street Light Fault Detection with Local Blockchain

This project is a beginner-friendly street light fault detection system that combines:

- **Machine Learning**: Random Forest model trained on street light sensor data
- **Backend**: Flask API in Python
- **Frontend**: HTML, CSS, JavaScript dashboard
- **Blockchain**: Local Ethereum logging with Ganache + Solidity + web3.py

The dashboard simulates live sensor values, sends them to the ML model, shows the prediction, and stores fault or repair events in a blockchain log.

## What the project does

- Generates live sensor data in Python
- Predicts whether the street light is **Healthy** or **Fault**
- Shows live values on a dashboard
- Displays blockchain logs for pole status and repair notes
- Plots an energy trend graph from simulated values

## Project structure

- `app.py` - Flask app, live simulation, prediction API, blockchain logging routes
- `train_model.py` - trains the Random Forest model
- `frontend/dashboard.html` - dashboard UI with live values, logs, and graph
- `blockchain/contract.sol` - simple Solidity smart contract
- `blockchain/web3_service.py` - blockchain helper for Flask
- `blockchain/contract_abi.json` - ABI used by Flask
- `dataset/street_light_data.csv` - training dataset
- `model/fault_model.pkl` - saved trained model

## Tech stack

| Part | Tech |
|---|---|
| ML | Random Forest |
| Language | Python |
| Backend | Flask |
| Frontend | HTML / CSS / JavaScript |
| Blockchain | Ethereum |
| Local blockchain | Ganache |
| Smart contract | Solidity |

## Features

- Live sensor values
- Fault prediction
- Blockchain logs
- System status
- Energy graph

## How the data flows

1. Flask generates simulated sensor readings.
2. The ML model predicts **Healthy** or **Fault**.
3. The dashboard displays the values and prediction.
4. The backend writes fault or repair logs to blockchain storage.
5. The dashboard refreshes blockchain logs and system status.

## Beginner setup guide for Ganache

### 1. Install the tools

Install these tools before testing the blockchain part:

- [Ganache](https://trufflesuite.com/ganache/)
- [MetaMask](https://metamask.io/)
- [Remix IDE](https://remix.ethereum.org/)

### 2. Start Ganache

1. Open Ganache.
2. Create a new workspace or quick chain.
3. Keep the RPC endpoint handy. The default for many setups is:
   - `http://127.0.0.1:7545`
4. Copy one account private key and the account address from Ganache.

### 3. Deploy the smart contract in Remix

1. Open Remix IDE.
2. Create a new file named `StreetLightLog.sol`.
3. Paste the contract from `blockchain/contract.sol`.
4. Compile with Solidity `^0.8.0`.
5. In the Deploy tab, choose **Injected Provider - MetaMask** or **Web3 Provider** depending on your flow.
6. Deploy the contract to the Ganache network.
7. Copy the deployed contract address.

### 4. Connect MetaMask to Ganache

1. Add a new network in MetaMask.
2. Use Ganache RPC details.
3. Import the same account that owns the deployed contract if needed.

### 5. Configure the project environment

1. Copy `.env.example` to `.env`.
2. Fill in your Ganache values:
   - `GANACHE_PROVIDER_URL`
   - `GANACHE_CONTRACT_ADDRESS`
   - `GANACHE_PRIVATE_KEY`
   - `GANACHE_ACCOUNT_ADDRESS`
   - `GANACHE_CHAIN_ID`

Example:

```env
GANACHE_PROVIDER_URL=http://127.0.0.1:7545
GANACHE_CONTRACT_ADDRESS=0x1234567890abcdef1234567890abcdef12345678
GANACHE_PRIVATE_KEY=your_private_key_here
GANACHE_ACCOUNT_ADDRESS=0xYourGanacheAccountAddress
GANACHE_CHAIN_ID=1337
```

### 6. Install dependencies

```bash
pip install -r requirements.txt
```

### 7. Run the app

```bash
python app.py
```

Or, if you want to force the project virtual environment on Windows:

```powershell
& ".venv/Scripts/python.exe" app.py
```

## How blockchain logging works

- Fault readings call the blockchain service with:
  - `poleId`
  - `status`
  - `timestamp`
  - `repairLog`
- Maintenance updates use the same log path with `Maintenance Updated` status.
- If Ganache is not configured, the app falls back to local demo logs so the dashboard still works.

## API routes

- `GET /` - dashboard
- `GET /generate-data` - generates live sensor values
- `POST /predict` - predicts fault status and stores a log entry
- `GET /api/live-update` - returns live values, prediction, blockchain logs, and system status
- `GET /blockchain-logs` - returns recent log entries
- `POST /maintenance` - stores a repair log
- `GET /system-status` - returns blockchain connection summary

## Notes for beginners

- You do not need to build a full blockchain from scratch.
- This project uses a small Solidity contract and a local Ethereum chain.
- If blockchain credentials are missing, the dashboard still works in demo mode.
- The ML model is already trained and saved in `model/fault_model.pkl`.

## Current implementation status

- Live sensor simulation is working.
- Fault prediction is working.
- Blockchain log UI is working.
- Maintenance logging is working in demo mode.
- Ganache connection will activate automatically once the `.env` values are filled in.
