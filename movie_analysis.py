import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import ast

# Load TMDB 5000 movies dataset
df = pd.read_csv("tmdb_5000_movies.csv")
print(df.head())

# Keep only movies with real budget and revenue values
cleaned_df = df[(df['budget']!=0)&(df['revenue']!=0)].copy()

# Create profit column: revenue minus budget
cleaned_df['profit'] = cleaned_df['revenue']-cleaned_df['budget']

# Sort all movies by revenue, highest first
sorted_df = cleaned_df.sort_values(by="revenue", ascending=False)

# Take the 10 highest-grossing movies
top_10_revenue = sorted_df.head(10)

# Chart 1: Top 10 highest-grossing movies
plt.figure(figsize=(10, 6))

sns.barplot(
    x="revenue",
    y="original_title",
    hue="original_title",
    legend=False,
    data=top_10_revenue,
    palette="viridis",
)

plt.title("Top 10 Highest-Grossing Movies", fontsize=14, fontweight="bold")
plt.xlabel("Revenue", fontsize=12)
plt.ylabel("Movie Title", fontsize=12)

plt.tight_layout()
plt.savefig('top_10_movies.png')

# Dictionary to accumulate total revenue per genre
genre_revenue={}

# Parse each movie's genres (JSON string) and add its revenue to each of its genres
for index,row in cleaned_df.iterrows():
    genres_list = ast.literal_eval(row['genres'])
    revenue = row['revenue']

    # Add this movie's revenue to every genre it belongs to
    for genre in genres_list:
        name = genre['name']
        if name in genre_revenue:
            genre_revenue[name]+=revenue
        else:
            genre_revenue[name]=revenue

# Convert genre-revenue dictionary into a DataFrame for plotting
genre_df = pd.DataFrame(list(genre_revenue.items()),columns=['genre','revenue'])

# Keep the top 10 genres by total revenue
genre_df = genre_df.sort_values(by='revenue', ascending=False).head(10)

# Chart 2: Top 10 genres by total revenue
plt.figure(figsize=(10, 6))

sns.barplot(
    x="revenue",
    y="genre",
    hue="genre",
    legend=False,
    data=genre_df,
    palette="viridis",
)

plt.title("Top 10 genres by revenue", fontsize=14, fontweight="bold")
plt.xlabel("Revenue", fontsize=12)
plt.ylabel("Genre", fontsize=12)

plt.tight_layout()
plt.savefig('top_genres_by_revenue.png')

# Chart 3: Budget vs Revenue correlation (each dot = one movie)
plt.figure(figsize=(10, 6))

sns.scatterplot(
    x="revenue",
    y="budget",
    hue="budget",
    legend=False,
    data = cleaned_df,
    palette="viridis",
)

plt.title("Revenue vs. Budget", fontsize=14, fontweight="bold")
plt.xlabel("Revenue", fontsize=12)
plt.ylabel("Budget", fontsize=12)

plt.tight_layout()
plt.savefig('revenue_vs_budget.png')

# Convert release_date strings into real dates (bad dates become NaT)
df['date_columns'] = pd.to_datetime(df['release_date'],errors = 'coerce')

# Extract only the year from each release date
df['year'] = df['date_columns'].dt.year

# Count movies per year, sorted by year for the time-series line
movies_per_year = df.groupby('year')['original_title'].count().sort_index(ascending=True)

# Chart 4: Movies released per year
plt.figure(figsize=(10, 6))
plt.plot(movies_per_year.index, movies_per_year.values, color='blue')
plt.title("Movies per Year", fontsize=14, fontweight="bold")
plt.xlabel("Year", fontsize=12)
plt.ylabel("Number of Movies", fontsize=12)
plt.tight_layout()
plt.savefig('movies_per_year.png')

# --- Content-Based Filtering Recommendation Engine ---

# Get movie title from user (matched case-insensitively)
movie_name = input("Enter the movie name you like : ")

# Find the liked movie's row in the dataset
movie_data=cleaned_df[cleaned_df['original_title'].str.lower() == movie_name.lower()]

# Grab the single matching row
movie_row = movie_data.iloc[0]

# Parse the liked movie's genres from JSON string
genres_list = ast.literal_eval(movie_row['genres'])

# Collect the liked movie's genre names into a list
liked_genres = []
for g in genres_list:
    liked_genres.append(g['name'])

# List to store movies sharing at least one genre
matches=[]

# Loop through all movies to find genre matches
for index,row in cleaned_df.iterrows():
    # Skip the liked movie itself
    if row['original_title'].lower() == movie_name.lower():
        continue
    row_genres = ast.literal_eval(row['genres'])
    row_names = [g['name'] for g in row_genres]
    # If any genre matches, keep this movie and move to next
    for name in row_names:
        if name in liked_genres:
            matches.append(row)
            break

# Rank matches by vote_average, keep top 5
movie_recommendations = pd.DataFrame(matches).sort_values(by='vote_average', ascending=False).head(5)

# Print the recommendations with title, rating and vote count
for index, row in movie_recommendations.iterrows():
    print(f"Title: {row['original_title']}, Vote Average: {row['vote_average']}, rating: {row['vote_count']}")