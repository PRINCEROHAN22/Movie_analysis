import streamlit as st
import pandas as pd
import ast

df = pd.read_csv("tmdb_5000_movies.csv")
cleaned_df = df[(df['budget']!=0) & (df['revenue']!=0)].copy()

st.title("🎬 Movie Recommendation Engine")
st.write("Welcome to the Movie Recommendation Engine! This application allows you to explore and analyze movie data from the TMDB 5000 dataset. You can filter movies based on various criteria and visualize insights about the movie industry.")
st.write("Pick a movie - get 5 recommendations using content-based filtering!")

movies_list = sorted(cleaned_df['original_title'].to_list())
picked_movie = st.selectbox("Choose a movie you like :", movies_list)

if st.button("Get Recommendations"):
    movie_row = cleaned_df[cleaned_df['original_title']==picked_movie].iloc[0]
    genres_list = ast.literal_eval(movie_row['genres'])

    liked_genres = []
    for genre in genres_list:
        liked_genres.append(genre['name'])

    matches=[]
    for index,row in cleaned_df.iterrows():
        if row['original_title']==picked_movie:
            continue
        row_genres = [genre['name'] for genre in ast.literal_eval(row['genres'])]
        for name in row_genres:
            if name in liked_genres:
                matches.append(row)
                break

    results = pd.DataFrame(matches).sort_values(by='vote_average',ascending=False).head(5)
    st.write(f"### Because you liked **{picked_movie}**, you might also like:")
    for index,row in results.iterrows():
        st.write(f"🎥 **{row['original_title']}** - ⭐ {row['vote_average']}")

st.write("----------")
st.write("## 📊 My Analysis")
st.image("top_10_movies.png")
st.image("top_genres_by_revenue.png")
st.image("revenue_vs_budget.png")
st.image("movies_per_year.png")
