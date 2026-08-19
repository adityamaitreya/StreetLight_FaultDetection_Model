# Street Light Fault Detection via Blockchain

This project is a smart street light monitoring system that uses Machine Learning to predict street light faults before failure occurs and uses Blockchain technology to securely store fault and maintenance records. The system is currently running on simulated data for testing and development purposes. The system analyzes sensor data such as voltage, current, temperature, and brightness to detect whether a street light is healthy or faulty. When a fault is detected, the information is displayed on a real-time dashboard and recorded on the blockchain using smart contracts, ensuring secure and tamper-proof logging for smart city maintenance systems.

## What the project does

- Generates live sensor data in Python
- Predicts whether the street light is **Healthy** or **Fault**
- Shows live values on a dashboard
- Displays blockchain logs for pole status and repair notes
- Plots an energy trend graph from simulated values

## Project structure

| File / Folder | Description |
|---|---|
| `app.py` | Flask app, live simulation, prediction API, blockchain logging routes |
| `train_model.py` | Trains the Random Forest model |
| `frontend/dashboard.html` | Dashboard UI with live values, logs, and graph |
| `blockchain/contract.sol` | Simple Solidity smart contract |
| `blockchain/web3_service.py` | Blockchain helper for Flask |
| `blockchain/contract_abi.json` | ABI used by Flask |
| `dataset/street_light_data.csv` | Training dataset |
| `model/fault_model.pkl` | Saved trained model |
| `zzdoc/` | Additional setup documentation |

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

## Setup procedure

### 1. Prerequisites

Install these tools before running the project:

- Python 3.10 or later
- [Ganache](https://trufflesuite.com/ganache/) (optional, for blockchain logging)
- [MetaMask](https://metamask.io/) (optional, for contract deployment)
- [Remix IDE](https://remix.ethereum.org/) (optional, for contract deployment)

### 2. Clone the repository

```bash
git clone https://github.com/adityamaitreya/StreetLight_FaultDetection_Model.git
cd StreetLight_FaultDetection_Model
```

### 3. Create a virtual environment (recommended)

**Windows (PowerShell):**

```powershell
python -m venv .venv
& ".venv/Scripts/Activate.ps1"
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

1. Copy `.env.example` to `.env` in the project root.
2. Fill in your Ganache values (optional — the app runs in demo mode without them):

```env
GANACHE_PROVIDER_URL=http://127.0.0.1:7545
GANACHE_CONTRACT_ADDRESS=0xYourDeployedContractAddress
GANACHE_PRIVATE_KEY=your_private_key_here
GANACHE_ACCOUNT_ADDRESS=0xYourGanacheAccountAddress
GANACHE_CHAIN_ID=1337
```

> **Important:** Never commit your `.env` file or private keys to Git. These are listed in `.gitignore`.

### 6. (Optional) Set up Ganache and deploy the smart contract

1. Open Ganache and create a new workspace or quick chain.
2. Note the RPC endpoint (default: `http://127.0.0.1:7545`).
3. Copy one account address and private key from Ganache.
4. Open [Remix IDE](https://remix.ethereum.org/), create `StreetLightLog.sol`, and paste the code from `blockchain/contract.sol`.
5. Compile with Solidity `^0.8.0`.
6. Deploy using **Injected Provider - MetaMask** or **Web3 Provider** connected to Ganache.
7. Copy the deployed contract address into your `.env` file.

For a detailed Ganache walkthrough, see [zzdoc/GANACHE_SETUP.md](zzdoc/GANACHE_SETUP.md).

### 7. (Optional) Retrain the ML model

The trained model is already included at `model/fault_model.pkl`. To retrain:

```bash
python train_model.py
```

### 8. Run the application

```bash
python app.py
```

Or on Windows with the project virtual environment:

```powershell
& ".venv/Scripts/python.exe" app.py
```

Open your browser at **http://127.0.0.1:5000** to view the dashboard.

## How the data flows

1. Flask generates simulated sensor readings.
2. The ML model predicts **Healthy** or **Fault**.
3. The dashboard displays the values and prediction.
4. The backend writes fault or repair logs to blockchain storage.
5. The dashboard refreshes blockchain logs and system status.

## API routes

| Method | Route | Description |
|---|---|---|
| `GET` | `/` | Dashboard UI |
| `GET` | `/generate-data` | Generates live sensor values |
| `POST` | `/predict` | Predicts fault status and stores a log entry |
| `GET` | `/api/live-update` | Returns live values, prediction, blockchain logs, and system status |
| `GET` | `/blockchain-logs` | Returns recent log entries |
| `POST` | `/maintenance` | Stores a repair log |
| `GET` | `/system-status` | Returns blockchain connection summary |

## Current implementation status

- Live sensor simulation is working
- Fault prediction is working
- Blockchain log UI is working
- Maintenance logging is working in demo mode
- Ganache connection activates automatically once `.env` values are filled in

## Notes

- You do not need to build a full blockchain from scratch.
- This project uses a small Solidity contract and a local Ethereum chain.
- If blockchain credentials are missing, the dashboard still works in demo mode.
- Use Ganache private keys only for local development — never use real wallet keys.
