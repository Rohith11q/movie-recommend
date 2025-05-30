import pandas as pd
import ast

# Load the datasets
movies = pd.read_csv('tmdb_5000_movies.csv')
credits = pd.read_csv('tmdb_5000_credits.csv')

# Merge the datasets on 'title'
movies = movies.merge(credits, on='title')

# Keep only required columns
movies = movies[['title', 'overview', 'genres', 'keywords', 'cast', 'crew']]

# Convert JSON-like strings to Python objects and extract values
def convert(obj):
    try:
        return [i['name'] for i in ast.literal_eval(obj)]
    except:
        return []

def convert_cast(obj):
    try:
        return [i['name'] for i in ast.literal_eval(obj)][:3]  # top 3 cast members
    except:
        return []

def get_director(obj):
    try:
        for i in ast.literal_eval(obj):
            if i['job'] == 'Director':
                return i['name']
    except:
        return ""
    return ""

# Apply transformations
movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)
movies['cast'] = movies['cast'].apply(convert_cast)
movies['crew'] = movies['crew'].apply(get_director)

# Fill missing overviews
movies['overview'] = movies['overview'].fillna('')

# Create a new 'tags' column combining all features
movies['tags'] = (
    movies['overview'] + " " +
    movies['genres'].apply(lambda x: " ".join(x)) + " " +
    movies['keywords'].apply(lambda x: " ".join(x)) + " " +
    movies['cast'].apply(lambda x: " ".join(x)) + " " +
    movies['crew']
)

# Final dataframe
final = movies[['title', 'tags']]
final['tags'] = final['tags'].apply(lambda x: x.lower())

# Save to new CSV
final.to_csv('cleaned_movies.csv', index=False)
print("✅ Cleaned data saved to 'cleaned_movies.csv'")