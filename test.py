from recommender import recommend

# Test the recommendation function
movie_name = "inception"  # You can change this to any movie title from the dataset
recommendations = recommend(movie_name)

if recommendations:
    print(f"\nTop 10 movies similar to '{movie_name}':\n")
    for i, movie in enumerate(recommendations, 1):
        print(f"{i}. {movie}")
else:
    print(f"❌ Movie '{movie_name}' not found in dataset.")