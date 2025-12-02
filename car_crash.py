# Maharashtra Education Society’s
# Institute of management and Career Courses
# A.Y. 2025-26
# FYMCA
# IT 11 Python Programming
# Practice Case study: Car_crashes
# Case Study Set (Car Crash Dataset)
# Case Study 1: NumPy Arrays & Universal Functions
# Problem: Using the car_crashes dataset, extract the speeding column as a NumPy
# array.
# • Compute the mean, median, and standard deviation.
# • Apply a universal function (e.g., np.sqrt) to transform values.
# • Compare speeding values against the national average (scalar).
# Case Study 2: Pandas Series & DataFrames
# Problem: Analyze the relationship between alcohol and total crashes.
# • Create a Pandas Series for alcohol.
# • Handle missing data (if any).
# • Drop entries where alcohol < 10.
# • Align data with total crashes and compute correlation.
# Case Study 3: Ranking & Sorting with Pandas
# Problem: Rank states by not_distracted crashes.
# • Sort values in descending order.
# • Display top 5 states.
# • Assign ranks to each state.
# Case Study 4: Matplotlib Visualization – Comparative Analysis
# Problem: Visualize the distribution of speeding vs alcohol.
# • Create a scatter plot with labels.
# • Add a histogram of total crashes.
# • Compare trends visually.
# Case Study 1: NumPy Arrays & Universal Functions
# import seaborn as sns, numpy as np
# df = sns.load_dataset('car_crashes')
# speeding = df['speeding'].values
# mean_val = np.mean(speeding)
# median_val = np.median(speeding)
# std_val = np.std(speeding)
# sqrt_vals = np.sqrt(speeding)
# comparison = speeding > mean_val
# Case Study 2: Pandas Series & DataFrames
# alcohol_series = df['alcohol']
# alcohol_series = alcohol_series.dropna()
# f
#  iltered = df[df['alcohol'] >= 10]
# aligned = filtered[['alcohol','total']]
# correlation = aligned.corr()
# Case Study 3: Ranking & Sorting with Pandas
# ranked = df[['abbrev','not_distracted']].sort_values(by='not_distracted',
# ascending=False)
# ranked['Rank'] = ranked['not_distracted'].rank(ascending=False)
# top5 = ranked.head(5)
# Case Study 4: Matplotlib Visualization – Comparative Analysis
# import matplotlib.pyplot as plt
# plt.scatter(df['speeding'], df['alcohol'])
# plt.xlabel('Speeding')
# plt.ylabel('Alcohol')
# plt.title('Speeding vs Alcohol crashes')
# plt.show()
# plt.hist(df['total'], bins=10, color='skyblue')
# plt.title('Distribution of Total Crashes')
# plt.show()
import seaborn as sns, numpy as np

df = sns.load_dataset('car_crashes')

# 1. Extract speeding column as NumPy array
speeding = df['speeding'].values
# OR → np.array(df['speeding'])

# 2. Basic statistics
mean_val = np.mean(speeding)      # average value
median_val = np.median(speeding)  # middle value
std_val = np.std(speeding)        # spread of data

# 3. Universal Function (ufunc)
sqrt_vals = np.sqrt(speeding)     # square root of each value

# 4. Compare speeding values with mean
comparison = speeding > mean_val   # Boolean array (True/False)

# 1. Create Pandas Series
alcohol_series = df['alcohol']

# 2. Handle missing data
alcohol_series = alcohol_series.dropna()

# 3. Drop entries where alcohol < 10
filtered = df[df['alcohol'] >= 10]

# 4. Align data with total crashes
aligned = filtered[['alcohol', 'total']]

# 5. Correlation
correlation = aligned.corr()


# Select required columns
ranked = df[['abbrev', 'not_distracted']]

# 1. Sort descending
ranked = ranked.sort_values(by='not_distracted', ascending=False)

# 2. Assign ranks
ranked['Rank'] = ranked['not_distracted'].rank(ascending=False)

# 3. Top 5 states
top5 = ranked.head(5)
print(top5)


import matplotlib.pyplot as plt

plt.scatter(df['speeding'], df['alcohol'], color='purple')
plt.xlabel('Speeding')
plt.ylabel('Alcohol')
plt.title('Speeding vs Alcohol Crashes')
plt.show()


plt.hist(df['total'], bins=10, color='skyblue', edgecolor='black')
plt.title('Distribution of Total Crashes')
plt.xlabel('Total Crashes')
plt.ylabel('Frequency')
plt.show()
