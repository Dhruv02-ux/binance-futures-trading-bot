import os
from binance.client import Client
from dotenv import load_dotenv

# .env file se keys load karne ke liye
load_dotenv()

def get_binance_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        raise ValueError("API Key and Secret must be set in the .env file")
        
    # testnet=True likhna mandatory hai taaki demo server connect ho
    return Client(api_key, api_secret, testnet=True)