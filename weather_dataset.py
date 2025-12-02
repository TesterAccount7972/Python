# ⭐ CASE STUDY SET 9 — Weather Dataset (Great for missing data + groupby) Tasks: Load any weather dataset (Seaborn’s version or custom). Fill missing temperature values with the median. Group by month and compute average rainfall. Plot histogram of temperature. Plot scatter of humidity vs windspeed.
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Weather dataset (custom)
data = {
    'month': ['Jan','Jan','Feb','Feb','Mar','Mar','Apr','Apr','May','May'],
    'temperature': [25, np.nan, 28, 30, np.nan, 35, 33, 34, 36, np.nan],
    'rainfall': [120, 135, 80, 90, 70, 95, 60, 75, 50, 65],
    'humidity': [70, 65, 68, 72, 75, 78, 60, 62, 58, 55],
    'windspeed': [10, 12, 14, 13, 11, 15, 9, 10, 8, 7]
}

weather = pd.DataFrame(data)
print("Weather Dataset:\n", weather)

# Fill missing temperatures
median_temp = weather['temperature'].median()
weather['temperature'] = weather['temperature'].fillna(median_temp)
print("\nAfter Filling Missing Temperatures:\n", weather)

# Average rainfall per month
avg_rainfall = weather.groupby('month')['rainfall'].mean()
print("\nAverage Rainfall per Month:\n", avg_rainfall)

# Histogram of temperature
plt.hist(weather['temperature'], bins=6, color='skyblue', edgecolor='black')
plt.title("Temperature Distribution")
plt.xlabel("Temperature")
plt.ylabel("Frequency")
plt.show()

# Scatter plot humidity vs windspeed
plt.scatter(weather['humidity'], weather['windspeed'], color='green')
plt.title("Humidity vs Windspeed")
plt.xlabel("Humidity")
plt.ylabel("Windspeed")
plt.show()
