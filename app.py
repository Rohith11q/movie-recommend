import streamlit as st
from recommender import recommend
import requests

# TMDB API key (replace with your actual key)
API_KEY = "92d3cc2ee5922e6941a3a05668f43f8e"

def fetch_poster(movie_name):
    url = f'https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}'
    response = requests.get(url)
    data = response.json()
    if data['results']:
        poster_path = data['results'][0].get('poster_path')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
    return "https://via.placeholder.com/500x750?text=No+Image"

# Streamlit UI
st.set_page_config(page_title="Movie Recommender", layout="wide")
st.title("🎬 Movie Recommender System")

movie_name = st.text_input("Enter a movie name (e.g. Inception)")

if st.button("Recommend"):
    if movie_name:
        recommendations = recommend(movie_name)
        if recommendations:
            st.subheader(f"Top 10 movies similar to '{movie_name}':")
            cols = st.columns(5)
            for i, rec_movie in enumerate(recommendations):
                with cols[i % 5]:
                    st.text(rec_movie)
                    st.image(fetch_poster(rec_movie), use_container_width=True)  # ✅ updated here
        else:
            st.error("❌ Movie not found in the database.")
    else:
        st.warning("Please enter a movie name.")