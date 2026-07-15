import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program (1).csv")

# ==========================
# DATE CONVERSION
# ==========================

df['Date'] = pd.to_datetime(df['Date'])

# ==========================
# CLEAN NUMERIC COLUMN
# ==========================

df['Children in HHS Care'] = (
    df['Children in HHS Care']
    .astype(str)
    .str.replace(',', '', regex=False)
)

df['Children in HHS Care'] = pd.to_numeric(
    df['Children in HHS Care'],
    errors='coerce'
)

# Remove missing values if any
df = df.dropna(subset=['Children in HHS Care'])

# Sort by Date
df = df.sort_values('Date')

# ==========================
# PREPARE DATA FOR PROPHET
# ==========================

forecast_df = df[['Date', 'Children in HHS Care']].copy()

forecast_df.rename(
    columns={
        'Date': 'ds',
        'Children in HHS Care': 'y'
    },
    inplace=True
)

# ==========================
# BUILD MODEL
# ==========================

model = Prophet(
    yearly_seasonality=True,
    weekly_seasonality=True,
    daily_seasonality=False
)

model.fit(forecast_df)

# ==========================
# FUTURE FORECAST
# ==========================

future = model.make_future_dataframe(periods=60)

forecast = model.predict(future)

# Negative values avoid
forecast['yhat'] = forecast['yhat'].clip(lower=0)

# ==========================
# FORECAST RESULTS
# ==========================

print("\n===== FORECAST RESULTS =====")
print(
    forecast[
        ['ds', 'yhat', 'yhat_lower', 'yhat_upper']
    ].tail(10)
)

# ==========================
# SAVE RESULTS
# ==========================

forecast[
    ['ds', 'yhat', 'yhat_lower', 'yhat_upper']
].to_csv(
    "forecast_results.csv",
    index=False
)

print("\nForecast saved as forecast_results.csv")

# ==========================
# FORECAST GRAPH
# ==========================

fig1 = model.plot(forecast)
plt.title("Children in HHS Care Forecast")
plt.xlabel("Date")
plt.ylabel("Children in HHS Care")
plt.show()

# ==========================
# TREND & SEASONALITY
# ==========================

fig2 = model.plot_components(forecast)
plt.show()