import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program (1).csv")

# Clean Column Names
df.columns = df.columns.str.strip().str.replace("*", "", regex=False)

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Convert Numeric Column
df["Children in HHS Care"] = (
    df["Children in HHS Care"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["Children in HHS Care"] = pd.to_numeric(
    df["Children in HHS Care"],
    errors="coerce"
)

# Trend Graph
plt.figure(figsize=(14,6))

plt.plot(
    df["Date"],
    df["Children in HHS Care"],
    color="royalblue",
    linewidth=2
)

plt.title("Children in HHS Care Trend")
plt.xlabel("Date")
plt.ylabel("Children")
plt.grid(True)

plt.show()