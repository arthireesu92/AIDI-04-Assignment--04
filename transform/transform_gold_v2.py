import pandas as pd

# Load existing gold dataset
df = pd.read_csv("data/gold/crypto_sentiment_daily.csv")

# Load holidays dataset
hol = pd.read_csv("data/silver/holidays.csv")

# Convert date
df["date"] = pd.to_datetime(df["date"])
hol["date"] = pd.to_datetime(hol["date"])

# Merge datasets
df = pd.merge(df, hol, on="date", how="left")

# Fill missing values
df["is_holiday"] = df["is_holiday"].fillna(0).astype(int)

# Save final dataset
df.to_csv("data/gold/final_dataset.csv", index=False)

print("✅ Final dataset created!")