# Ganache Setup Guide

This guide shows how to set up Ganache for this project and how to get the values needed for the `.env` file.

## What you need

- Ganache
- MetaMask
- Remix IDE
- This project already cloned locally

## 1. Start Ganache

1. Open Ganache.
2. Create a new local workspace or quick blockchain.
3. Make sure the RPC server is running.
4. Note the RPC URL. Common default:
   - `http://127.0.0.1:7545`
5. Keep Ganache open while testing the app.

## 2. Get a Ganache account and private key

1. In Ganache, open the account list.
2. Select one account.
3. Copy the account address.
4. Open the account details.
5. Copy the private key for that account.

Use these values in the `.env` file:

- `GANACHE_ACCOUNT_ADDRESS` = the Ganache account address
- `GANACHE_PRIVATE_KEY` = the private key for that same account

Important:
- Use this private key only for local development.
- Do not use a real wallet private key.

## 3. Connect MetaMask to Ganache

1. Open MetaMask.
2. Add a new network.
3. Set the RPC URL to the Ganache RPC URL.
4. Use the Ganache chain ID if needed.
5. Import the same Ganache account into MetaMask using the private key.

This lets you see the same local account in both Ganache and MetaMask.

## 4. Deploy the smart contract in Remix

1. Open Remix IDE: https://remix.ethereum.org
2. Create a new Solidity file.
3. Paste the contract from `blockchain/contract.sol`.
4. Compile the contract with Solidity `^0.8.0`.
5. Open the Deploy and Run Transactions panel.
6. Select the correct environment:
   - `Injected Provider - MetaMask` if you want Remix to use MetaMask
   - `Web3 Provider` if you want to connect directly to Ganache
7. Make sure Remix is connected to the same Ganache network.
8. Click Deploy.

## 5. Get the contract address

After deployment:

1. Look at the deployed contract panel in Remix.
2. Copy the deployed contract address.
3. Put that address into your `.env` file as:

```env
GANACHE_CONTRACT_ADDRESS=0xYourDeployedContractAddress
```

## 6. Fill in the `.env` file

Create a file named `.env` in the project root and copy values from `.env.example`.

Example:

```env
GANACHE_PROVIDER_URL=http://127.0.0.1:7545
GANACHE_CONTRACT_ADDRESS=0x1234567890abcdef1234567890abcdef12345678
GANACHE_PRIVATE_KEY=your_ganache_private_key_here
GANACHE_ACCOUNT_ADDRESS=0xYourGanacheAccountAddress
GANACHE_CHAIN_ID=1337
```

## 7. Install dependencies

Run:

```bash
pip install -r requirements.txt
```

If you are using the project virtual environment on Windows, you can run:

```powershell
& ".venv/Scripts/python.exe" -m pip install -r requirements.txt
```

## 8. Start the Flask app

Run:

```bash
python app.py
```

Or with the project virtual environment:

```powershell
& ".venv/Scripts/python.exe" app.py
```

## 9. Check that blockchain logging works

When the app starts:

- Live sensor values should show on the dashboard
- Fault predictions should appear as Healthy or Fault
- Blockchain logs should update in the dashboard
- If Ganache is configured correctly, the backend will write to the local chain

## 10. If blockchain is not connected

If the dashboard shows demo mode or local logs only, check:

- Ganache is running
- RPC URL is correct
- Contract address is correct
- Private key belongs to the same Ganache account
- The contract is deployed on the same Ganache network
- The `.env` file is in the project root
- Flask was restarted after editing `.env`

## Quick checklist

- [ ] Ganache running
- [ ] MetaMask connected to Ganache
- [ ] Contract deployed in Remix
- [ ] Contract address copied
- [ ] Ganache account private key copied
- [ ] `.env` file created
- [ ] Flask restarted
- [ ] Dashboard shows blockchain logs

## Project values used by Flask

- `GANACHE_PROVIDER_URL`
- `GANACHE_CONTRACT_ADDRESS`
- `GANACHE_PRIVATE_KEY`
- `GANACHE_ACCOUNT_ADDRESS`
- `GANACHE_CHAIN_ID`

## Notes

- This project uses Ganache only for local development.
- The smart contract stores simple street light status logs.
- The backend falls back to local demo logs if Ganache is not configured.
