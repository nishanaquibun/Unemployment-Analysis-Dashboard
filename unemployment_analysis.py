# =========================================================
#   UNEMPLOYMENT ANALYSIS IN INDIA USING PYTHON
#   FINAL UPDATED PROFESSIONAL CODE
# =========================================================

# =========================
# IMPORT LIBRARIES
# =========================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# GRAPH SETTINGS
# =========================

plt.style.use("ggplot")
sns.set_theme(style="whitegrid")

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

# =========================
# CLEAN COLUMN NAMES
# =========================

df.columns = df.columns.str.strip()
df.columns = df.columns.str.lower()

# =========================
# DISPLAY BASIC INFORMATION
# =========================

print("\n========== FIRST 5 ROWS ==========\n")
print(df.head())

print("\n========== COLUMN NAMES ==========\n")
print(df.columns)

print("\n========== DATASET INFO ==========\n")
print(df.info())

print("\n========== STATISTICAL SUMMARY ==========\n")
print(df.describe())

# =========================
# CHECK MISSING VALUES
# =========================

print("\n========== MISSING VALUES ==========\n")
print(df.isnull().sum())

# =========================
# REMOVE MISSING VALUES
# =========================

df.dropna(inplace=True)

# =========================
# CONVERT DATE COLUMN
# =========================

df['date'] = pd.to_datetime(df['date'])

# =========================
# EXTRACT MONTH AND YEAR
# =========================

df['month'] = df['date'].dt.month
df['year'] = df['date'].dt.year

# =========================
# RENAME COLUMNS
# =========================

df.rename(columns={
    'estimated unemployment rate (%)': 'unemployment_rate',
    'estimated employed': 'employed',
    'estimated labour participation rate (%)': 'labour_participation',
    'region': 'state'
}, inplace=True)

# =========================
# CLEANED DATA PREVIEW
# =========================

print("\n========== CLEANED DATA ==========\n")
print(df.head())

# =========================================================
# 1. OVERALL UNEMPLOYMENT TREND
# =========================================================

plt.figure(figsize=(15,6))

sns.lineplot(
    x='date',
    y='unemployment_rate',
    data=df,
    marker='o'
)

plt.title("Overall Unemployment Rate Trend in India", fontsize=20)
plt.xlabel("Date", fontsize=14)
plt.ylabel("Unemployment Rate (%)", fontsize=14)

plt.xticks(rotation=45)

plt.savefig("overall_unemployment_trend.png")
plt.show()

# =========================================================
# 2. STATE-WISE UNEMPLOYMENT ANALYSIS
# =========================================================

state_unemployment = (
    df.groupby('state')['unemployment_rate']
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(18,8))

sns.barplot(
    x=state_unemployment.index,
    y=state_unemployment.values
)

plt.title("Average State-wise Unemployment Rate", fontsize=20)
plt.xlabel("States", fontsize=14)
plt.ylabel("Average Unemployment Rate (%)", fontsize=14)

plt.xticks(rotation=90)

plt.savefig("overall_unemployment_trend.png")
plt.show()

# =========================================================
# 3. COVID-19 IMPACT ANALYSIS
# =========================================================

before_covid = df[df['date'] < '2020-03-01']
after_covid = df[df['date'] >= '2020-03-01']

before_avg = before_covid['unemployment_rate'].mean()
after_avg = after_covid['unemployment_rate'].mean()

print("\n========== COVID-19 IMPACT ==========\n")

print(f"Average Unemployment Before COVID : {before_avg:.2f}%")
print(f"Average Unemployment After COVID  : {after_avg:.2f}%")

# COVID Comparison Visualization

covid_df = pd.DataFrame({
    'Period': ['Before COVID', 'After COVID'],
    'Average Unemployment Rate': [before_avg, after_avg]
})

plt.figure(figsize=(8,6))

sns.barplot(
    x='Period',
    y='Average Unemployment Rate',
    data=covid_df
)

plt.title("Impact of COVID-19 on Unemployment", fontsize=18)
plt.ylabel("Unemployment Rate (%)", fontsize=14)

plt.savefig("overall_unemployment_trend.png")
plt.show()

# =========================================================
# 4. MONTHLY UNEMPLOYMENT TREND
# =========================================================

monthly_trend = (
    df.groupby('month')['unemployment_rate']
    .mean()
)

plt.figure(figsize=(12,6))

sns.lineplot(
    x=monthly_trend.index,
    y=monthly_trend.values,
    marker='o'
)

plt.title("Monthly Unemployment Trend", fontsize=18)
plt.xlabel("Month", fontsize=14)
plt.ylabel("Average Unemployment Rate (%)", fontsize=14)

plt.savefig("overall_unemployment_trend.png")
plt.show()

# =========================================================
# 5. CORRELATION HEATMAP
# =========================================================

numeric_df = df.select_dtypes(include=np.number)

plt.figure(figsize=(10,6))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap='coolwarm',
    linewidths=1
)

plt.title("Correlation Heatmap", fontsize=18)

plt.savefig("overall_unemployment_trend.png")
plt.show()

# =========================================================
# 6. TOP 10 STATES WITH HIGHEST UNEMPLOYMENT
# =========================================================

top_states = state_unemployment.head(10)

plt.figure(figsize=(14,6))

sns.barplot(
    x=top_states.index,
    y=top_states.values
)

plt.title("Top 10 States with Highest Unemployment", fontsize=18)
plt.xlabel("States")
plt.ylabel("Unemployment Rate (%)")

plt.xticks(rotation=45)

plt.savefig("overall_unemployment_trend.png")
plt.show()

# =========================================================
# 7. LABOUR PARTICIPATION VS UNEMPLOYMENT
# =========================================================

plt.figure(figsize=(12,6))

sns.scatterplot(
    x='labour_participation',
    y='unemployment_rate',
    data=df,
    s=100
)

plt.title("Labour Participation vs Unemployment", fontsize=18)
plt.xlabel("Labour Participation Rate (%)")
plt.ylabel("Unemployment Rate (%)")

plt.savefig("overall_unemployment_trend.png")
plt.show()

# =========================================================
# 8. STATE-WISE COVID IMPACT
# =========================================================

covid_state = (
    after_covid.groupby('state')['unemployment_rate']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(14,6))

sns.barplot(
    x=covid_state.index,
    y=covid_state.values
)

plt.title("Top States Affected During COVID-19", fontsize=18)
plt.xlabel("States")
plt.ylabel("Average Unemployment Rate (%)")

plt.xticks(rotation=45)

plt.savefig("overall_unemployment_trend.png")
plt.show()

# =========================================================
# 9. YEAR-WISE ANALYSIS
# =========================================================

yearly_trend = (
    df.groupby('year')['unemployment_rate']
    .mean()
)

plt.figure(figsize=(8,5))

sns.barplot(
    x=yearly_trend.index,
    y=yearly_trend.values
)

plt.title("Year-wise Average Unemployment", fontsize=18)
plt.xlabel("Year")
plt.ylabel("Average Unemployment Rate (%)")

plt.savefig("overall_unemployment_trend.png")
plt.show()


# =========================================================
# 10. FINAL INSIGHTS
# =========================================================

print("\n===================================================")
print("                PROJECT INSIGHTS")
print("===================================================\n")

print("1. COVID-19 caused a sharp rise in unemployment.")
print("2. Several Indian states experienced high unemployment rates.")
print("3. Lockdown periods significantly affected employment.")
print("4. Labour participation changed during economic slowdown.")
print("5. Some states recovered faster after COVID restrictions eased.")

print("\n===================================================")
print("      UNEMPLOYMENT ANALYSIS COMPLETED SUCCESSFULLY")
print("===================================================")