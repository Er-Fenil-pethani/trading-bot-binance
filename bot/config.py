"""
Application configuration.
Loads environment variables required by the Binance client.
"""

import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_SECRET_KEY")

BASE_URL = "https://testnet.binancefuture.com"

if not API_KEY:
    raise ValueError("BINANCE_API_KEY is missing in .env")

if not API_SECRET:
    raise ValueError("BINANCE_SECRET_KEY is missing in .env")