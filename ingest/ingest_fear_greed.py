import requests
import json
from datetime import datetime
import os

# Ensure folder exists
os.makedirs("data/bronze/fear_greed", exist_ok=True)

# Timestamp
ts = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")

# API call
url = "https://api.alternative.me/fng/"
params = {
    "limit": 365,
    "format": "json"
}

response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()

# Save file
file_path = f"data/bronze/fear_greed/fng_{ts}.json"
with open(file_path, "w") as f:
    json.dump(data, f)

print("✅ Fear & Greed data saved:", file_path)