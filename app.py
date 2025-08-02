import streamlit as st
from recommender import recommend
import requests

# TMDB API Key (replace with your own key)
API_KEY = "92d3cc2ee5922e6941a3a05668f43f8e"

# ---- Login System ----
def login():
    st.title("🔐 Login to Movie Recommender")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    login_btn = st.button("Login")

    if login_btn:
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("❌ Invalid username or password")

# ---- Session State for Login ----
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    login()
    st.stop()

# ---- App Config ----
st.set_page_config(page_title="Movie Recommender", layout="wide")
st.title("🎬 Movie Recommender System")

# ---- Fetch Poster Function ----
def fetch_poster(movie_name):
    try:
        url = f'https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}'
        response = requests.get(url, timeout=5)
        data = response.json()
        if data['results']:
            poster_path = data['results'][0].get('poster_path')
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except requests.exceptions.RequestException as e:
        st.warning(f"⚠ Could not fetch poster: {e}")
    return "https://via.placeholder.com/500x750?text=No+Image"

# ---- Movie Recommender ----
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
                    st.image(fetch_poster(rec_movie), use_container_width=True)
        else:
            st.error("❌ Movie not found in the database.")
    else:
        st.warning("⚠ Please enter a movie name.")