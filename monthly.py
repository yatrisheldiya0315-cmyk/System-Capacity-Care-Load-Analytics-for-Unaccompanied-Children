import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program (1).csv")

# Clean Column Names
df.columns = df.columns.str.strip().str.replace("*", "", regex=False)

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Convert Numeric
df["Children in HHS Care"] = (
    df["Children in HHS Care"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["Children in HHS Care"] = pd.to_numeric(
    df["Children in HHS Care"],
    errors="coerce"
)

# Month
df["Month"] = df["Date"].dt.month_name()

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly = df.groupby("Month")["Children in HHS Care"].mean()

monthly = monthly.reindex(month_order)

# Graph
plt.figure(figsize=(12,6))

monthly.plot(
    kind="bar",
    color="orange"
)

plt.title("Monthly Average HHS Care")
plt.xlabel("Month")
plt.ylabel("Average Children")
plt.xticks(rotation=45)

plt.show()