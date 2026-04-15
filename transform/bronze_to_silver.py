import json
import pandas as pd
import glob

files = glob.glob("data/bronze/binance/*.json")
latest = sorted(files)[-1]

with open(latest, "r") as f:
    raw = json.load(f)

df = pd.DataFrame(raw, columns=[
    "open_time", "open", "high", "low", "close", "volume",
    "close_time", "qav", "trades", "tb_base", "tb_quote", "ignore"
])

df["date"] = pd.to_datetime(df["open_time"], unit="ms").dt.date
df["btc_close"] = df["close"].astype(float)
df["btc_volume"] = df["volume"].astype(float)

btc = df[["date", "btc_close", "btc_volume"]]

btc.to_csv("data/silver/btc_daily_clean.csv", index=False)

print("✅ Binance Silver created")