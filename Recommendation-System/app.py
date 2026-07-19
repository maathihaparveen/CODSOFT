import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Read dataset
import os

print("Absolute path:", os.path.abspath("movies.csv"))
print("Exists:", os.path.exists("movies.csv"))
print("Is file:", os.path.isfile("movies.csv"))
print("Is directory:", os.path.isdir("movies.csv"))

movies = pd.read_csv("movies.csv/movies.csv")


# Convert genres into vectors
cv = CountVectorizer()
vectors = cv.fit_transform(movies["genres"])

# Calculate similarity
similarity = cosine_similarity(vectors)

# Recommendation function
def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    return [movies.iloc[i[0]].title for i in movie_list]

# Streamlit UI
st.title("🎬 Movie Recommendation System")

selected_movie = st.selectbox(
    "Choose a Movie",
    movies["title"].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommendations:
        st.write(movie)