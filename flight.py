# Problem Statement
#
# Analyze monthly flight passenger counts.
#
# Tasks:
#
# Load the flights dataset.
#
# Display first 6 rows.
#
# Pivot data → rows: month, columns: year.
#
# Heatmap of flight traffic (month vs year).
#
# Line plot showing passengers for year 1950.
#
# Identify the month with max passengers (use idxmax).
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
flights = sns.load_dataset("flights")

# First 6 rows
print("First 6 rows:\n", flights.head(6))

# Pivot table
pivot_table = flights.pivot(index='month', columns='year', values='passengers')
print("\nPivot Table:\n", pivot_table)

# Heatmap
plt.figure(figsize=(10,6))
sns.heatmap(pivot_table, annot=True, fmt='d', cmap='YlOrRd')
plt.title("Flight Traffic (Month vs Year)")
plt.show()

# Line plot for year 1950
year_1950 = flights[flights['year'] == 1950]

plt.figure(figsize=(7,4))
plt.plot(year_1950['month'], year_1950['passengers'], marker='o')
plt.title("Flight Passengers in 1950")
plt.xlabel("Month")
plt.ylabel("Passengers")
plt.xticks(rotation=45)
plt.show()

# Month with maximum passengers
max_month = flights.set_index('month')['passengers'].idxmax()
print("\nMonth with maximum passengers:", max_month)
