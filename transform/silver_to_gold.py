import json
import pandas as pd
import glob

files = glob.glob("data/bronze/fear_greed/*.json")
latest = sorted(files)[-1]

with open(latest, "r") as f:
    raw = json.load(f)

df = pd.DataFrame(raw["data"])

df["date"] = pd.to_datetime(df["timestamp"], unit="s").dt.date
df["fear_greed_value"] = df["value"].astype(int)
df["fear_greed_label"] = df["value_classification"]

fg = df[["date", "fear_greed_value", "fear_greed_label"]]

fg.to_csv("data/silver/fear_greed_clean.csv", index=False)

print("✅ Fear & Greed Silver created")

