import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="HHS Dashboard", layout="wide")

st.title("📊 System Capacity & Care Load Analytics")

# -------------------------------
# Load Dataset
# -------------------------------
df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program (1).csv")

# Clean Column Names
df.columns = df.columns.str.strip().str.replace("*", "", regex=False)

# Date
df["Date"] = pd.to_datetime(df["Date"])

# Numeric Columns
cols = [
    "Children apprehended and placed in CBP custody",
    "Children in CBP custody",
    "Children transferred out of CBP custody",
    "Children in HHS Care",
    "Children discharged from HHS Care"
]

for col in cols:
    df[col] = (
        df[col]
        .astype(str)
        .str.replace(",", "", regex=False)
    )
    df[col] = pd.to_numeric(df[col], errors="coerce")

# -------------------------------
# KPI
# -------------------------------
st.header("📌 Key Performance Indicators")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Average HHS Care",
    int(df["Children in HHS Care"].mean())
)

c2.metric(
    "Maximum HHS Care",
    int(df["Children in HHS Care"].max())
)

c3.metric(
    "Minimum HHS Care",
    int(df["Children in HHS Care"].min())
)

# -------------------------------
# Trend Graph
# -------------------------------
st.header("📈 Trend Analysis")

fig, ax = plt.subplots(figsize=(12,4))

ax.plot(
    df["Date"],
    df["Children in HHS Care"],
    color="blue"
)

ax.set_xlabel("Date")
ax.set_ylabel("Children")
ax.grid(True)

st.pyplot(fig)

# -------------------------------
# Monthly Analysis
# -------------------------------
st.header("📅 Monthly Analysis")

df["Month"] = df["Date"].dt.month_name()

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly = df.groupby("Month")["Children in HHS Care"].mean()

monthly = monthly.reindex(month_order)

fig, ax = plt.subplots(figsize=(10,4))

monthly.plot(kind="bar", color="orange", ax=ax)

ax.set_ylabel("Average Children")

st.pyplot(fig)

# -------------------------------
# Yearly Analysis
# -------------------------------
st.header("📊 Yearly Analysis")

df["Year"] = df["Date"].dt.year

yearly = df.groupby("Year")["Children in HHS Care"].mean()

fig, ax = plt.subplots(figsize=(6,4))

yearly.plot(kind="bar", color="green", ax=ax)

ax.set_ylabel("Average Children")

st.pyplot(fig)

# -------------------------------
# Dataset Preview
# -------------------------------
if st.checkbox("Show Dataset"):
    st.dataframe(df)

st.success("Dashboard Loaded Successfully ✅")
# -------------------------------
# Forecast Graph
# -------------------------------
st.header("🔮 Forecast Analysis")

forecast = pd.read_csv("forecast_results.csv")

forecast["ds"] = pd.to_datetime(forecast["ds"])

fig, ax = plt.subplots(figsize=(12,5))

ax.plot(
    forecast["ds"],
    forecast["yhat"],
    color="red",
    linewidth=2,
    label="Forecast"
)

ax.fill_between(
    forecast["ds"],
    forecast["yhat_lower"],
    forecast["yhat_upper"],
    alpha=0.3
)

ax.set_title("Future Forecast")
ax.set_xlabel("Date")
ax.set_ylabel("Children in HHS Care")

ax.legend()

st.pyplot(fig)