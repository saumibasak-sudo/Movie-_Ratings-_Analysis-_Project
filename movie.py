# Movie Ratings Analysis Project
# Beginner-friendly Python code

# Step 0: Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the Dataset
# Replace 'tmdb_movies.csv' with your CSV file path
import os
print("Current working directory:", os.getcwd())

df = pd.read_csv('tmdb_5000_movies.csv')


# Step 2: Inspect the Data
print(df.head())
print(df.info())
print(df.describe())

# Step 3: Data Cleaning
# Convert release_date to datetime and extract year
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
df['release_year'] = df['release_date'].dt.year

# Drop rows with missing ratings or release year
df = df.dropna(subset=['vote_average', 'release_year'])

# For simplicity, we'll keep only primary genre (first genre in list)
df['primary_genre'] = df['genres'].str.split('|').str[0]

# Step 4: Exploratory Data Analysis (EDA)

# 4a. Average Rating per Genre
genre_rating = df.groupby('primary_genre')['vote_average'].mean().sort_values(ascending=False)
print("Average Rating per Genre:\n", genre_rating)

# 4b. Average Rating per Year
year_rating = df.groupby('release_year')['vote_average'].mean()

# 4c. Top 10 Movies by Rating
top_movies = df[['title', 'release_year', 'vote_average']].sort_values(by='vote_average', ascending=False).head(10)
print("Top 10 Movies:\n", top_movies)

# Step 5: Visualization

# 5a. Bar Chart: Average Rating by Genre
plt.figure(figsize=(10,6))
sns.barplot(x=genre_rating.index, y=genre_rating.values, palette="viridis")
plt.title('Average Movie Rating by Genre')
plt.ylabel('Average Rating')
plt.xlabel('Genre')
plt.xticks(rotation=45)
plt.show()

# 5b. Line Chart: Average Rating Over Years
plt.figure(figsize=(12,6))
sns.lineplot(x=year_rating.index, y=year_rating.values)
plt.title('Average Movie Rating Over Years')
plt.ylabel('Average Rating')
plt.xlabel('Year')
plt.show()

# 5c. Boxplot: Rating Distribution by Genre
plt.figure(figsize=(12,6))
sns.boxplot(x='primary_genre', y='vote_average', data=df)
plt.title('Rating Distribution by Genre')
plt.xticks(rotation=45)
plt.show()

# 5d. Optional: Scatter Plot of Rating vs. Number of Votes
plt.figure(figsize=(10,6))
sns.scatterplot(x='vote_count', y='vote_average', data=df)
plt.title('Movie Rating vs Number of Votes')
plt.xlabel('Number of Votes')
plt.ylabel('Average Rating')
plt.show()
