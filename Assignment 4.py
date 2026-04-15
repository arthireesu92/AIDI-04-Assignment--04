import streamlit as st
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns
# LOAD DATA
df = pd.read_csv(r"C:\Users\ARTHI\Downloads\crypto_pipeline_SUBMISSION_READY\data\gold\crypto_sentiment_daily.csv")
import os
print(os.getcwd())
# Convert date
df['date'] = pd.to_datetime(df['date'])
# CREATE NEW VARIABLES
# Example: daily return (if not present)
if 'return' not in df.columns:
    df['return'] = df['close'].pct_change()

# Sentiment category
df['sentiment_category'] = pd.cut(
    df['sentiment'],
    bins=[-1, -0.2, 0.2, 1],
    labels=['Negative', 'Neutral', 'Positive']
)

# Holiday flag (simple example)
holidays = ['2024-01-01', '2024-12-25']
df['is_holiday'] = df['date'].astype(str).isin(holidays)

# Drop NA
df = df.dropna()
# STREAMLIT UI
st.title("Crypto Sentiment Analysis App")
# SECTION 1: OVERVIEW
st.header("Project Overview")

st.write("""
This project analyzes crypto returns and sentiment.
A holiday dataset was added to examine whether trading behavior changes on holidays.
""")
# SECTION 2: DATA PREVIEW
st.header("Data Preview")

st.write(df.head())
st.write(df.describe())
# SECTION 3: VISUALS
st.header("Visualizations")

# Time Series
st.subheader("Return Over Time")
fig, ax = plt.subplots()
ax.plot(df['date'], df['return'])
st.pyplot(fig)

# Boxplot (Holiday vs Non-Holiday)
st.subheader("Returns: Holiday vs Non-Holiday")
fig, ax = plt.subplots()
sns.boxplot(x='is_holiday', y='return', data=df, ax=ax)
st.pyplot(fig)

# Scatter (Correlation)
st.subheader("Sentiment vs Return")
fig, ax = plt.subplots()
sns.scatterplot(x='sentiment', y='return', data=df, ax=ax)
st.pyplot(fig)
# SECTION 4: HYPOTHESIS TESTS
st.header("Hypothesis Testing")
# 1. ONE-SAMPLE T-TEST
st.subheader("1. One-Sample T-Test")

t_stat, p_val = stats.ttest_1samp(df['return'], 0)

st.write(f"T-statistic: {t_stat}")
st.write(f"P-value: {p_val}")

if p_val < 0.05:
    st.write("Mean return is significantly different from 0")
else:
    st.write("No significant difference from 0")
    # 2. TWO-SAMPLE T-TEST
    st.subheader("2. Two-Sample T-Test (Holiday vs Non-Holiday)")

holiday = df[df['is_holiday'] == True]['return']
non_holiday = df[df['is_holiday'] == False]['return']

t_stat, p_val = stats.ttest_ind(holiday, non_holiday)

st.write(f"T-statistic: {t_stat}")
st.write(f"P-value: {p_val}")
# 3. CHI-SQUARE TEST
st.subheader("3. Chi-Square Test")

cont_table = pd.crosstab(df['sentiment_category'], df['is_holiday'])

chi2, p, dof, exp = stats.chi2_contingency(cont_table)

st.write("Contingency Table:")
st.write(cont_table)

st.write(f"Chi-square: {chi2}")
st.write(f"P-value: {p}")
# 4. VARIANCE TEST (F-TEST)
st.subheader("4. Variance Comparison")

var1 = np.var(holiday)
var2 = np.var(non_holiday)

f_stat = var1 / var2

st.write(f"F-statistic: {f_stat}")
# 5. CORRELATION
st.subheader("5. Correlation")

corr, p_val = stats.pearsonr(df['sentiment'], df['return'])

st.write(f"Correlation: {corr}")
st.write(f"P-value: {p_val}")
# SECTION 5: LIMITATIONS
st.header("Limitations")

st.write("""
- Correlation does not imply causation
- Holiday dataset is limited
- Crypto market runs 24/7
- External factors not included
""")