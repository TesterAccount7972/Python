# Tasks:
#
# Load the tips dataset.
#
# Add a new column tip_percent = (tip / total_bill) * 100.
#
# Use .apply() to classify tip:
#
# 20% → “Excellent”
#
# 10–20% → “Good”
#
# < 10% → “Poor”
#
# Count number of each tip category (value_counts).
#
# Plot a pie chart of tip categories.
#
# Find average tip_percent for each gender.
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
tips = sns.load_dataset("tips")

# Add tip percentage column
tips['tip_percent'] = (tips['tip'] / tips['total_bill']) * 100

# Classification function
def classify_tip(percent):
    if percent > 20:
        return "Excellent"
    elif percent >= 10:
        return "Good"
    else:
        return "Poor"

# Apply classification
tips['tip_category'] = tips['tip_percent'].apply(classify_tip)

# Count categories
category_counts = tips['tip_category'].value_counts()
print("Tip Category Counts:\n", category_counts)

# Pie chart
plt.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%', startangle=90)
plt.title("Distribution of Tip Categories")
plt.show()

# Average tip percent by gender
avg_tip_gender = tips.groupby('sex')['tip_percent'].mean()
print("\nAverage Tip Percentage by Gender:\n", avg_tip_gender)
