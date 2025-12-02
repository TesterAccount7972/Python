# ⭐ CASE STUDY SET 1 — Titanic Dataset (Seaborn)
#
# (Excellent for Pandas + plotting + statistics)
#
# Problem Statement
#
# You are provided with the Titanic dataset containing information about passengers.
#
# Tasks:
#
# Load the Titanic dataset.
#
# Display the first 12 rows and check data types.
#
# Handle missing values in the age column (fill with mean).
#
# Create a DataFrame summarizing average age grouped by gender (sex).
#
# Plot a bar chart of survival count per gender.
#
# Plot a histogram of passenger ages.
#
# Check correlation between age and fare
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
titanic = sns.load_dataset("titanic")

# First 12 rows & data types
print("\nFirst 12 rows:\n", titanic.head(12))
print("\nData Types:\n")
print(titanic.info())

# Fill missing age values
titanic['age'] = titanic['age'].fillna(titanic['age'].mean())

# Average age by gender
avg_age_by_gender = titanic.groupby('sex')['age'].mean()
print("\nAverage Age by Gender:\n", avg_age_by_gender)

# Bar chart: Survival count per gender
plt.figure(figsize=(6,4))
sns.countplot(x='sex', hue='survived', data=titanic)
plt.title("Survival Count per Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.legend(title="Survived", labels=["No", "Yes"])
plt.show()

# Histogram: Age Distribution
plt.hist(titanic['age'], bins=20, color='skyblue', edgecolor='black')
plt.title("Age Distribution of Titanic Passengers")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# Correlation: Age & Fare
correlation = titanic[['age', 'fare']].corr()
print("\nCorrelation between Age and Fare:\n", correlation)
