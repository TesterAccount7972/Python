# Problem Statement Analyze movie data. Tasks: Create a DataFrame manually with columns: title, year, rating, duration. Sort movies by rating (descending). Filter movies released after 2015. Compute average duration. Plot bar chart of rating per movie. Rank movies by duration
import pandas as pd
import matplotlib.pyplot as plt

# Create DataFrame
data = {
    'title': ['Movie A', 'Movie B', 'Movie C', 'Movie D'],
    'year': [2018, 2014, 2020, 2016],
    'rating': [7.8, 6.5, 8.2, 7.0],
    'duration': [120, 105, 140, 95]
}

movies = pd.DataFrame(data)
print("Movie Data:\n", movies)

# Sort movies by rating
sorted_movies = movies.sort_values(by='rating', ascending=False)
print("\nMovies Sorted by Rating (High → Low):\n", sorted_movies)

# Filter movies released after 2015
recent_movies = movies[movies['year'] > 2015]
print("\nMovies Released After 2015:\n", recent_movies)

# Average duration
avg_duration = movies['duration'].mean()
print("\nAverage Movie Duration:", avg_duration)

# Bar chart of ratings
plt.bar(movies['title'], movies['rating'], color='skyblue')
plt.title("Movie Ratings")
plt.xlabel("Movie Title")
plt.ylabel("Rating")
plt.show()

# Rank movies by duration
movies['duration_rank'] = movies['duration'].rank(ascending=False)
print("\nMovies Ranked by Duration:\n", movies)
