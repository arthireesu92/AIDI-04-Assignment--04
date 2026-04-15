import requests
import json
from datetime import datetime
import os

# Ensure folder exists
os.makedirs("data/bronze/binance", exist_ok=True)

# Timestamp
ts = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")

# API call
url = "https://api.binance.com/api/v3/klines"
params = {
    "symbol": "BTCUSDT",
    "interval": "1d",
    "limit": 365
}

response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()

# Save file
file_path = f"data/bronze/binance/btc_{ts}.json"
with open(file_path, "w") as f:
    json.dump(data, f)

print("✅ Binance data saved:", file_path)
