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

# Year
df["Year"] = df["Date"].dt.year

yearly = df.groupby("Year")["Children in HHS Care"].mean()

# Graph
plt.figure(figsize=(8,6))

yearly.plot(
    kind="bar",
    color="green"
)

plt.title("Yearly Average HHS Care")
plt.xlabel("Year")
plt.ylabel("Average Children")
plt.xticks(rotation=0)

plt.show()