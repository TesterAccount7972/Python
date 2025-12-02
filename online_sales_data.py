# CASE STUDY SET 10 — Online Sales Data
#
# (Exam-level PG question)
#
# Tasks:
#
# Create a DataFrame for sales: product, units_sold, price, category.
#
# Create column total_revenue = units_sold * price.
#
# Find product with max revenue.
#
# Group data by category and sum total_revenue.
#
# Plot bar chart of revenue by category.

import pandas as pd
import matplotlib.pyplot as plt

# Create DataFrame
sales = pd.DataFrame({
    'product': ['Laptop', 'Phone', 'Watch', 'Tablet', 'Headphones'],
    'units_sold': [50, 120, 80, 40, 150],
    'price': [70000, 30000, 15000, 25000, 5000],
    'category': ['Electronics', 'Electronics', 'Accessories', 'Electronics', 'Accessories']
})

print("Sales Data:\n", sales)

# Create total_revenue column
sales['total_revenue'] = sales['units_sold'] * sales['price']
print("\nSales with Total Revenue:\n", sales)

# Product with max revenue
max_revenue_product = sales.loc[sales['total_revenue'].idxmax()]
print("\nProduct with Maximum Revenue:\n", max_revenue_product)

# Revenue by category
category_revenue = sales.groupby('category')['total_revenue'].sum()
print("\nRevenue by Category:\n", category_revenue)

# Bar chart
category_revenue.plot(kind='bar', color=['purple', 'skyblue'])
plt.title("Total Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Total Revenue")
plt.show()
