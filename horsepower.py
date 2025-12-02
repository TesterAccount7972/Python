# Tasks: Load the mpg dataset. Show first 10 rows & check missing values. Fill missing horsepower with median. Filter cars with mpg > 25. Group by origin and show average mpg. Plot scatter of horsepower vs mpg. Plot boxplot of mpg grouped by cylinders.
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
mpg = sns.load_dataset("mpg")

# Show first 10 rows & missing values
print("First 10 rows:\n", mpg.head(10))
print("\nMissing Values in Each Column:\n", mpg.isnull().sum())

# Fill missing horsepower with median
median_hp = mpg['horsepower'].median()
mpg['horsepower'] = mpg['horsepower'].fillna(median_hp)

# Filter mpg > 25
efficient_cars = mpg[mpg['mpg'] > 25]
print("\nCars with MPG > 25:\n", efficient_cars)

# Group by origin
avg_mpg_origin = mpg.groupby('origin')['mpg'].mean()
print("\nAverage MPG by Origin:\n", avg_mpg_origin)

# Scatter plot (horsepower vs mpg)
plt.figure(figsize=(7,5))
sns.scatterplot(data=mpg, x='horsepower', y='mpg')
plt.title("MPG vs Horsepower")
plt.xlabel("Horsepower")
plt.ylabel("Miles per Gallon (MPG)")
plt.show()

# Boxplot of mpg grouped by cylinders
plt.figure(figsize=(7,5))
sns.boxplot(data=mpg, x='cylinders', y='mpg')
plt.title("MPG Distribution by Cylinder Count")
plt.xlabel("Cylinders")
plt.ylabel("MPG")
plt.show()
