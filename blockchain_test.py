from web3 import Web3
from dotenv import load_dotenv
import os

load_dotenv()

ganache_url = os.getenv("GANACHE_PROVIDER_URL")

web3 = Web3(Web3.HTTPProvider(ganache_url))

print("Connected:", web3.is_connected())
