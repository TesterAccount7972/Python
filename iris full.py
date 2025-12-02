# #problem statement
# #u r provided with the iris dataset containing measurements of sepal length width of three species of flowers(setosa,versicolor,virginica)
# #1.load the iris dataset from seaborn
# #2.display 1st 10 rows and basic statistics(mean,median,variance)of the sepal_length column using numpy
# #3.create pandas dataframe summary showing the average petal_length for each species
# #4.plot a scatter plot of sepal_length vs petal_length,coloring points by species
# #5.plot a histogram of sepal_length
#
# import seaborn as sns
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
#
# #1.load the iris dataset from seaborn
# iris = sns.load_dataset("iris")
#
# #2.display 1st 10 rows and basic statistics(mean,median,variance)of the sepal_length column using numpy
# print("First 10 rows:\n", iris.head(10))
# sepal_arr = np.array(iris['sepal_length'])
# print("Mean:",sepal_arr.mean())
# print("Median:",np.median(sepal_arr))
# print("Variance:",sepal_arr.var())
#
# #3.create pandas dataframe summary showing the average petal_length for each species
# avg_petal = iris.groupby('species')['petal_length'].mean()
# print("\nAverage petal length per species:\n",avg_petal)
#
# #4.plot a scatter plot of sepal_length vs petal_length,coloring points by species
# plt.figure(figsize=(6,4))
# sns.scatterplot(data=iris, x='sepal_length', y='petal_length', hue='species')
# plt.title('Sepal Length vs Petal Length by species')
# plt.show()
#
# #5.plot a histogram of sepal_length
# plt.hist(iris['sepal_length'], bins=15,color='pink',edgecolor='black')
# plt.title("Sepal Length Distribution")
# plt.xlabel("Sepal Length")
# plt.ylabel("Frequency")
# plt.show()
#
# #case study 2
# #problem statement
# #analyze differences between species
# #2.create pandas dataframe showing average sepal_width for each species
# #3.rank species by average petal_width
# #4.plot a bar chart comparing average sepal_width across species
#
# #2.create pandas dataframe showing average sepal_width for each species
# avg_sepal = iris.groupby('species')['sepal_width'].mean()
# print(avg_sepal)
#
# #3.rank species by average petal_width
# avg_petal_width = iris.groupby('species')['petal_width'].mean().sort_values
# print(avg_petal_width)
#
# #4.plot a bar chart comparing average sepal_width across species
# avg_sepal.plot(kind='bar',color=['red','green','blue'])
# plt.title("Average sepal width by species")
# plt.ylabel("Sepal Width")
# plt.show()
#
#
# #case study 3
# #problem statement
# #visualize variation in petal length
# #2.create pandas summary of min,max and median petal_length per species
# #3.display the summary table
# #4.plot a boxplot of petal_length grouped by species
#
# #2.create pandas summary of min,max and median petal_length per species
# summary = iris.groupby('species')['petal_length'].agg(['min','max','median'])
#
# #3.display the summary table
# print(summary)
#
# #4.plot a boxplot of petal_length grouped by species
# sns.boxplot(data=iris, x='species', y='petal_length')
# plt.title("Petal length distribution by species")
# plt.show()    for each casestudy give seprate full solution
# Case Study 1
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# 1. Load dataset
iris = sns.load_dataset("iris")

# 2. Show first 10 rows and basic statistics for sepal_length
print("First 10 rows:\n", iris.head(10))

sepal_arr = np.array(iris['sepal_length'])   # convert to NumPy array
print("\nSepal length statistics (NumPy):")
print("Mean    :", np.mean(sepal_arr))
print("Median  :", np.median(sepal_arr))
print("Variance:", np.var(sepal_arr))

# 3. Average petal_length for each species
avg_petal = iris.groupby('species')['petal_length'].mean()
print("\nAverage petal length per species:\n", avg_petal)

# 4. Scatter plot: sepal_length vs petal_length colored by species
plt.figure(figsize=(6,4))
sns.scatterplot(data=iris, x='sepal_length', y='petal_length', hue='species')
plt.title('Sepal Length vs Petal Length by species')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend(title='Species')
plt.show()

# 5. Histogram of sepal_length
plt.figure(figsize=(6,4))
plt.hist(iris['sepal_length'], bins=15, color='pink', edgecolor='black')
plt.title("Sepal Length Distribution")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.show()



# Case Study 2
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

iris = sns.load_dataset("iris")

# 1. Average sepal_width per species
avg_sepal = iris.groupby('species')['sepal_width'].mean()
print("Average sepal width per species:\n", avg_sepal)

# 2. Rank species by average petal_width (descending order)
avg_petal_width = iris.groupby('species')['petal_width'].mean().sort_values(ascending=False)
print("\nAverage petal width (ranked, high -> low):\n", avg_petal_width)

# 3. Bar chart comparing average sepal_width across species
plt.figure(figsize=(6,4))
avg_sepal.plot(kind='bar', color=['red','green','blue'])
plt.title("Average Sepal Width by Species")
plt.xlabel("Species")
plt.ylabel("Average Sepal Width (cm)")
plt.show()


# Case Study 3
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

iris = sns.load_dataset("iris")

# 1. Summary (min, max, median) of petal_length per species
summary = iris.groupby('species')['petal_length'].agg(['min', 'max', 'median'])
print("Petal length summary per species:\n", summary)

# 2. Display is done by the print above

# 3. Boxplot of petal_length grouped by species
plt.figure(figsize=(7,4))
sns.boxplot(data=iris, x='species', y='petal_length', palette='pastel', notch=True)
plt.title("Petal Length Distribution by Species")
plt.xlabel("Species")
plt.ylabel("Petal Length (cm)")
plt.show()
