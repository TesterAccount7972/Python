# Problem Statement
#
# Analyze diamond pricing based on features.
#
# Tasks:
#
# Load the diamonds dataset.
#
# Show shape → number of rows/columns.
#
# Create a summary of average price grouped by cut.
#
# Rank cuts based on price (descending).
#
# Find correlation between carat, depth, and price.
#
# Plot a scatter plot of carat vs price.
#
# Plot histogram of diamond price.
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
diamonds = sns.load_dataset("diamonds")

# Shape
print("Shape of Dataset (rows, columns):", diamonds.shape)

# Average price by cut
avg_price_cut = diamonds.groupby('cut')['price'].mean()
print("\nAverage Price by Cut:\n", avg_price_cut)

# Rank cuts by price
ranked_cuts = avg_price_cut.sort_values(ascending=False)
print("\nCuts Ranked by Price (High → Low):\n", ranked_cuts)

# Correlation between carat, depth, and price
corr = diamonds[['carat', 'depth', 'price']].corr()
print("\nCorrelation Between Carat, Depth, and Price:\n", corr)

# Scatter plot of carat vs price
plt.figure(figsize=(7,5))
sns.scatterplot(data=diamonds, x='carat', y='price', alpha=0.5)
plt.title("Carat vs Price")
plt.xlabel("Carat")
plt.ylabel("Price")
plt.show()

# Histogram of diamond price
plt.figure(figsize=(7,4))
plt.hist(diamonds['price'], bins=30, color='skyblue', edgecolor='black')
plt.title("Distribution of Diamond Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()
