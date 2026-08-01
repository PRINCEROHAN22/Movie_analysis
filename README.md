# 🎬 Movie Analysis & Recommendation Engine

Data analysis of 4,800+ TMDB movies with a rule-based recommendation
engine built on content-based filtering — the same technique behind
Netflix's "because you watched".

## 📊 Features
- Top 10 highest-grossing movies
- Top 10 genres by total revenue
- Budget vs Revenue correlation analysis
- Movies released per year (time series)
- **Recommendation Engine**: type a movie → get top 5 similar movies
  ranked by ratings (content-based filtering, no external AI APIs)

## 🧠 How the Recommender Works
1. Parses each movie's genres from JSON data
2. Finds movies sharing genres with the movie you like
3. Ranks matches by vote_average and returns the top 5

## ⚠️ Assumptions & Notes (honesty matters)
- Genre revenue counts a movie's FULL revenue toward EACH of its
  genres (double counting by design — shows genre presence in
  high-revenue films, not industry totals)
- Dataset ends in 2017, so the final year in the time-series
  chart is a data cutoff, not a real industry decline

## 🛠️ Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn

## 🚀 How to Run
1. Install: pip install pandas matplotlib seaborn
2. Run: python movie_analysis.py
3. Charts save as PNG; then type any movie name for recommendations

## 📁 Dataset
TMDB 5000 Movies (Kaggle)