import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load the cleaned movie data
movies = pd.read_csv('cleaned_movies.csv')

# Convert text into vectors using CountVectorizer
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(movies['tags']).toarray()

# Calculate similarity between movies using cosine similarity
similarity = cosine_similarity(vectors)

# Function to recommend movies
def recommend(movie):
    movie = movie.lower()

    # Check if movie is in our dataset
    if movie not in movies['title'].str.lower().values:
        return []

    # Get the index of the movie
    index = movies[movies['title'].str.lower() == movie].index[0]
    distances = similarity[index]

    # Get list of (movie_index, similarity_score)
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:11]

    # Get top 10 recommended movie titles
    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies