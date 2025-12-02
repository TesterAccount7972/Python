# Analyze tipping behavior in a restaurant.
#
# Tasks:
#
# Load tips dataset from Seaborn.
#
# Show first 10 rows with describe().
#
# Compute the mean, median & variance of the total_bill.
#
# Create a Pandas Series for the tip column.
#
# Filter rows where tip > 5.
#
# Calculate average tip for each day using groupby.
#
# Plot a scatter plot of total_bill vs tip with hue = sex.
#
# Create a boxplot of tip by day.
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
tips = sns.load_dataset("tips")

# First 10 rows + summary
print("First 10 rows:\n", tips.head(10))
print("\nSummary Statistics:\n", tips.describe())

# Mean, Median, Variance of total_bill
bill_array = np.array(tips['total_bill'])
print("\nMean Total Bill:", bill_array.mean())
print("Median Total Bill:", np.median(bill_array))
print("Variance of Total Bill:", bill_array.var())

# Tip Series
tip_series = pd.Series(tips['tip'])
print("\nTip Series:\n", tip_series.head())

# Filter: tip > 5
large_tips = tips[tips['tip'] > 5]
print("\nRows where tip > 5:\n", large_tips)

# Groupby: Average tip by day
avg_tip_day = tips.groupby('day')['tip'].mean()
print("\nAverage Tip per Day:\n", avg_tip_day)

# Scatter plot
plt.figure(figsize=(6,4))
sns.scatterplot(data=tips, x='total_bill', y='tip', hue='sex')
plt.title("Total Bill vs Tip by Gender")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.show()

# Boxplot
plt.figure(figsize=(6,4))
sns.boxplot(data=tips, x='day', y='tip')
plt.title("Tip Distribution per Day")
plt.xlabel("Day")
plt.ylabel("Tip Amount")
plt.show()
