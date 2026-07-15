import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program (1).csv")

# ==========================
# DATE COLUMN CONVERT
# ==========================

df['Date'] = pd.to_datetime(df['Date'])

# ==========================
# NUMERIC COLUMNS CLEAN
# ==========================

numeric_cols = [
    'Children apprehended and placed in CBP custody',
    'Children in CBP custody',
    'Children transferred out of CBP custody',
    'Children in HHS Care',
    'Children discharged from HHS Care'
]

for col in numeric_cols:
    df[col] = df[col].astype(str).str.replace(',', '', regex=False)
    df[col] = pd.to_numeric(df[col], errors='coerce')

# ==========================
# CHECK DATA TYPES
# ==========================

print("\nData Types:")
print(df.dtypes)

# ==========================
# MONTH & YEAR
# ==========================

df['Month'] = df['Date'].dt.month
df['Year'] = df['Date'].dt.year

# ==========================
# KPI ANALYSIS
# ==========================

print("\n===== KPI ANALYSIS =====")

print("Average Children in HHS Care:",
      round(df['Children in HHS Care'].mean(), 2))

print("Maximum Children in HHS Care:",
      df['Children in HHS Care'].max())

print("Minimum Children in HHS Care:",
      df['Children in HHS Care'].min())

print("Average Children in CBP Custody:",
      round(df['Children in CBP custody'].mean(), 2))

print("Total Children Discharged:",
      df['Children discharged from HHS Care'].sum())

# ==========================
# MONTHLY ANALYSIS
# ==========================

monthly_avg = df.groupby('Month')['Children in HHS Care'].mean()

print("\n===== MONTHLY AVERAGE =====")
print(monthly_avg)

plt.figure(figsize=(10,5))
monthly_avg.plot(kind='bar')
plt.title("Monthly Average Children in HHS Care")
plt.xlabel("Month")
plt.ylabel("Average Children")
plt.grid(True)
plt.show()

# ==========================
# YEARLY ANALYSIS
# ==========================

yearly_avg = df.groupby('Year')['Children in HHS Care'].mean()

print("\n===== YEARLY AVERAGE =====")
print(yearly_avg)

plt.figure(figsize=(8,5))
yearly_avg.plot(kind='bar')
plt.title("Yearly Average Children in HHS Care")
plt.xlabel("Year")
plt.ylabel("Average Children")
plt.grid(True)
plt.show()

# ==========================
# TREND GRAPH
# ==========================

plt.figure(figsize=(12,5))
plt.plot(df['Date'], df['Children in HHS Care'])
plt.title("Children in HHS Care Over Time")
plt.xlabel("Date")
plt.ylabel("Children in HHS Care")
plt.grid(True)
plt.show()