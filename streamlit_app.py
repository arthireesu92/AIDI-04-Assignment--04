import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# -----------------------------
# LOAD DATA
# -----------------------------
try:
    df = pd.read_csv("data/gold/final_dataset.csv")
except:
    st.error("❌ File not found. Make sure final_dataset.csv exists in data/gold/")
    st.stop()

df["date"] = pd.to_datetime(df["date"])

# -----------------------------
# TITLE
# -----------------------------
st.title("📊 Crypto Sentiment")

# -----------------------------
# DATA PREVIEW
# -----------------------------
st.header("1. Data Preview")
st.write(df.head())

st.subheader("Summary Statistics")
st.write(df.describe())

# -----------------------------
# VISUALIZATION
# -----------------------------
st.header("2. BTC Price Trend")

fig, ax = plt.subplots()
ax.plot(df["date"], df["btc_close"])
ax.set_xlabel("Date")
ax.set_ylabel("BTC Price")
ax.set_title("BTC Price Over Time")

st.pyplot(fig)

# -----------------------------
# ONE-SAMPLE T-TEST
# -----------------------------
st.header("3. One-Sample T-Test")

t_stat, p_val = stats.ttest_1samp(df["btc_daily_return"].dropna(), 0)

st.write("H0: Mean BTC return = 0")
st.write("H1: Mean BTC return ≠ 0")
st.write("T-statistic:", round(t_stat, 4))
st.write("P-value:", round(p_val, 4))

# -----------------------------
# TWO-SAMPLE T-TEST
# -----------------------------
st.header("4. Holiday vs Non-Holiday Returns")

holiday = df[df["is_holiday"] == 1]["btc_daily_return"].dropna()
non_holiday = df[df["is_holiday"] == 0]["btc_daily_return"].dropna()

if len(holiday) > 0 and len(non_holiday) > 0:
    t2, p2 = stats.ttest_ind(holiday, non_holiday, equal_var=False)

    st.write("T-statistic:", round(t2, 4))
    st.write("P-value:", round(p2, 4))
else:
    st.warning("Not enough holiday data")

# -----------------------------
# CHI-SQUARE TEST
# -----------------------------
st.header("5. Chi-Square Test")

table = pd.crosstab(df["positive_return"], df["is_holiday"])

chi2, p, _, _ = stats.chi2_contingency(table)

st.write("Contingency Table:")
st.write(table)

st.write("Chi-square:", round(chi2, 4))
st.write("P-value:", round(p, 4))

# -----------------------------
# VARIANCE COMPARISON
# -----------------------------
st.header("6. Variance Comparison")

if len(holiday) > 0 and len(non_holiday) > 0:
    var1 = holiday.var()
    var2 = non_holiday.var()

    f_stat = var1 / var2 if var2 != 0 else 0

    st.write("Holiday Variance:", round(var1, 6))
    st.write("Non-Holiday Variance:", round(var2, 6))
    st.write("F-statistic:", round(f_stat, 4))
else:
    st.warning("Not enough data for variance test")

# -----------------------------
# CORRELATION
# -----------------------------
st.header("7. Correlation (Volume vs Return)")

corr, p_corr = stats.pearsonr(
    df["btc_volume"].dropna(),
    df["btc_daily_return"].dropna()
)

st.write("Correlation:", round(corr, 4))
st.write("P-value:", round(p_corr, 4))

# -----------------------------
# END MESSAGE
# -----------------------------
st.success("✅ App running successfully!")