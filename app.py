# =========================================================
# 🇮🇳 UNEMPLOYMENT ANALYSIS DASHBOARD IN INDIA
# PROFESSIONAL STREAMLIT DASHBOARD
# =========================================================

# =========================
# IMPORT LIBRARIES
# =========================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# =========================
# PAGE CONFIGURATION
# =========================

st.set_page_config(
    page_title="Unemployment Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.block-container {
    padding-top: 1rem;
}

h1, h2, h3, h4 {
    color: white;
}

[data-testid="metric-container"] {
    background-color: #1E1E1E;
    border: 1px solid #333;
    padding: 15px;
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE SECTION
# =========================

st.title("📊 Unemployment Analysis in India")
st.markdown("### COVID-19 Impact on Employment Trends")

st.markdown("---")

# =========================
# LOAD DATASET
# =========================

@st.cache_data
def load_data():

    df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

    # Clean column names
    df.columns = df.columns.str.strip()
    df.columns = df.columns.str.lower()

    # Convert date column
    df['date'] = pd.to_datetime(df['date'])

    # Extract month/year
    df['month'] = df['date'].dt.month
    df['year'] = df['date'].dt.year

    # Rename columns
    df.rename(columns={
        'estimated unemployment rate (%)': 'unemployment_rate',
        'estimated employed': 'employed',
        'estimated labour participation rate (%)': 'labour_participation',
        'region': 'state'
    }, inplace=True)

    return df

with st.spinner("Loading dashboard..."):
    df = load_data()

# =========================
# SIDEBAR FILTERS
# =========================

st.sidebar.header("🔍 Dashboard Filters")

selected_states = st.sidebar.multiselect(
    "Select States",
    options=df['state'].unique(),
    default=df['state'].unique()[:5]
)

selected_year = st.sidebar.selectbox(
    "Select Year",
    options=sorted(df['year'].unique())
)

# =========================
# FILTER DATA
# =========================

filtered_df = df[
    (df['state'].isin(selected_states)) &
    (df['year'] == selected_year)
]

# =========================
# KPI METRICS
# =========================

avg_unemployment = round(
    filtered_df['unemployment_rate'].mean(), 2
)

max_unemployment = round(
    filtered_df['unemployment_rate'].max(), 2
)

avg_labour = round(
    filtered_df['labour_participation'].mean(), 2
)

total_employed = int(
    filtered_df['employed'].sum()
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Unemployment",
    f"{avg_unemployment}%"
)

col2.metric(
    "Highest Unemployment",
    f"{max_unemployment}%"
)

col3.metric(
    "Labour Participation",
    f"{avg_labour}%"
)

col4.metric(
    "Total Employed",
    f"{total_employed:,}"
)

st.markdown("---")

# =========================================================
# UNEMPLOYMENT TREND
# =========================================================

st.subheader("📈 Unemployment Trend Over Time")

fig = px.line(
    filtered_df,
    x='date',
    y='unemployment_rate',
    color='state',
    markers=True,
    title='Unemployment Rate Trend'
)

fig.update_layout(
    template='plotly_dark',
    xaxis_title='Date',
    yaxis_title='Unemployment Rate (%)'
)

st.plotly_chart(fig, use_container_width=True)

# =========================================================
# STATE-WISE ANALYSIS
# =========================================================

st.subheader("🏙️ State-wise Average Unemployment")

state_data = (
    filtered_df.groupby('state')['unemployment_rate']
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

fig = px.bar(
    state_data,
    x='state',
    y='unemployment_rate',
    color='unemployment_rate',
    title='Average State-wise Unemployment'
)

fig.update_layout(
    template='plotly_dark',
    xaxis_title='State',
    yaxis_title='Unemployment Rate (%)'
)

st.plotly_chart(fig, use_container_width=True)

# =========================================================
# COVID-19 IMPACT ANALYSIS
# =========================================================

st.subheader("🦠 COVID-19 Impact Analysis")

before_covid = df[df['date'] < '2020-03-01']
after_covid = df[df['date'] >= '2020-03-01']

before_avg = before_covid['unemployment_rate'].mean()
after_avg = after_covid['unemployment_rate'].mean()

covid_df = pd.DataFrame({
    'Period': ['Before COVID', 'After COVID'],
    'Unemployment Rate': [before_avg, after_avg]
})

fig = px.bar(
    covid_df,
    x='Period',
    y='Unemployment Rate',
    color='Period',
    title='Impact of COVID-19 on Unemployment'
)

fig.update_layout(template='plotly_dark')

st.plotly_chart(fig, use_container_width=True)

# =========================================================
# MONTHLY TREND
# =========================================================

st.subheader("📅 Monthly Unemployment Trend")

monthly_data = (
    filtered_df.groupby('month')['unemployment_rate']
    .mean()
    .reset_index()
)

fig = px.line(
    monthly_data,
    x='month',
    y='unemployment_rate',
    markers=True,
    title='Monthly Unemployment Trend'
)

fig.update_layout(
    template='plotly_dark',
    xaxis_title='Month',
    yaxis_title='Unemployment Rate (%)'
)

st.plotly_chart(fig, use_container_width=True)

# =========================================================
# TOP 10 STATES
# =========================================================

st.subheader("🚨 Top 10 States with Highest Unemployment")

top_states = (
    df.groupby('state')['unemployment_rate']
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_states,
    x='state',
    y='unemployment_rate',
    color='unemployment_rate',
    title='Top 10 States with Highest Unemployment'
)

fig.update_layout(
    template='plotly_dark',
    xaxis_title='State',
    yaxis_title='Unemployment Rate (%)'
)

st.plotly_chart(fig, use_container_width=True)

# =========================================================
# PIE CHART
# =========================================================

st.subheader("🥧 State-wise Unemployment Distribution")

pie_data = (
    filtered_df.groupby('state')['unemployment_rate']
    .mean()
    .reset_index()
)

fig = px.pie(
    pie_data,
    names='state',
    values='unemployment_rate',
    title='State-wise Distribution'
)

fig.update_layout(template='plotly_dark')

st.plotly_chart(fig, use_container_width=True)

# =========================================================
# SCATTER PLOT
# =========================================================

st.subheader("📌 Labour Participation vs Unemployment")

fig = px.scatter(
    filtered_df,
    x='labour_participation',
    y='unemployment_rate',
    color='state',
    size='unemployment_rate',
    hover_data=['state'],
    title='Labour Participation vs Unemployment'
)

fig.update_layout(template='plotly_dark')

st.plotly_chart(fig, use_container_width=True)

# =========================================================
# DATA TABLE
# =========================================================

st.subheader("📄 Dataset Preview")

st.dataframe(filtered_df)

# =========================================================
# DOWNLOAD BUTTON
# =========================================================

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv,
    file_name='filtered_unemployment_data.csv',
    mime='text/csv'
)

# =========================================================
# INSIGHTS SECTION
# =========================================================

st.subheader("💡 Key Insights")

st.success("COVID-19 caused a major increase in unemployment across India.")

st.warning("Several states experienced extremely high unemployment rates during lockdown.")

st.info("Labour participation fluctuated significantly during economic slowdown.")

st.success("Some regions recovered faster after COVID restrictions were relaxed.")

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <center>
    <h4>Developed by ❤️ Nisha </h4>
    </center>
    """,
    unsafe_allow_html=True
)