import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load your dataset (update path + filename)
df = pd.read_csv("weather_dataset_5years.csv")

# 2. Quick check
print(df.head())
print(df.info())

# ✅ Make sure your Date column is parsed correctly
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# 3. Handle missing values (basic cleaning)
df = df.dropna()   # or df.fillna(method="ffill")

# 4. Add Month column for grouping
df["Month"] = df["Date"].dt.month

# 5. Visualizations
plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Temperature"], color="tomato", label="Temp (°C)")
plt.title("Daily Temperature Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.show()

# Rainfall by Month
monthly_rain = df.groupby("Month")["Rainfall"].sum()
monthly_rain.plot(kind="bar", figsize=(8,5), color="skyblue")
plt.title("Monthly Rainfall")
plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")
plt.show()

# Histogram - Wind Speed
sns.histplot(df["WindSpeed"], bins=20, kde=True, color="green")
plt.title("Wind Speed Distribution")
plt.show()

# Heatmap
sns.heatmap(df[["Temperature","Humidity","Rainfall","WindSpeed"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.show()
