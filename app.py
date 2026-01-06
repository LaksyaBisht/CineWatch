import streamlit as st  # Import Streamlit for building the UI
import pickle  # Import pickle for loading pre-trained models and data
import pandas as pd  # Import pandas for handling data in DataFrame format
import sklearn  # Import scikit-learn for machine learning utilities (though not used directly in the code here)
import requests  # Import requests to make API calls to fetch movie posters

# Function to fetch movie poster using MovieDB API
def fetch_poster(movie_id):
    # Make a GET request to the MovieDB API using the provided movie ID
    try:
        response = requests.get(
            f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=6dcad31867b94db75f218de40696d097&language=en-US'
        )
        data = response.json()

        # Check if 'poster_path' exists and is not None
        if data.get('poster_path'):
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
        else:
            # Provide a placeholder image if no poster is available
            return "https://via.placeholder.com/500x750?text=No+Poster+Available"
    except Exception as e:
        # Handle API errors and return a placeholder image
        print(f"Error fetching poster for movie_id {movie_id}: {e}")
        return "https://via.placeholder.com/500x750?text=Error+Fetching+Poster"


# Function to recommend similar movies based on the selected movie
def recommend(selected_movie):
    # Find the index of the selected movie from the movies_list DataFrame
    movie_index = movies_list[movies_list['title']==selected_movie].index[0]
    # Retrieve similarity scores of all movies with respect to the selected movie
    distances = similarity[movie_index]
    # Sort the movies based on similarity and pick the top 5 similar movies (excluding the selected movie)
    movies = sorted(list(enumerate(distances)), reverse=True, key = lambda x:x[1])[1:26]

    # Lists to store recommended movie names and their corresponding posters
    recommended_movies = []
    recommended_movies_poster = []
    for i in movies:
        # Get the movie_id for the movie from the DataFrame (needed to fetch the poster)
        movie_id = movies_list.iloc[i[0]].movie_id
        # Append the movie title to the recommended_movies list
        recommended_movies.append(movies_list.iloc[i[0]].title)
        # Fetch the movie poster using the movie_id and append it to the recommended_movies_poster list
        recommended_movies_poster.append(fetch_poster(movie_id))
    
    # Return the list of recommended movie titles and their posters
    return recommended_movies, recommended_movies_poster


# Load the similarity matrix and movies list (pre-saved using pickle)
similarity = pickle.load(open('similarity.pkl', 'rb'))
movies_list = pickle.load(open('movies.pkl', 'rb'))  # This is a DataFrame containing movie data

# Extract movie titles for the selectbox in the UI
movies_title = movies_list['title'].values
# Set the title of the Streamlit web page
st.title('Movie Recommender System')

# Create a selectbox for the user to select a movie
selected_movie = st.selectbox(
    'Enter Movie name',
    movies_title  # List of movie titles for the selectbox
)

# Fetch the poster for the selected movie
selected_movie_index = movies_list[movies_list['title'] == selected_movie].index[0]
selected_movie_id = movies_list.iloc[selected_movie_index].movie_id
selected_movie_poster = fetch_poster(selected_movie_id)

# Display the selected movie name and poster
st.image(selected_movie_poster, width=300)

# If the user clicks the 'Recommend' button
if st.button('Recommend'):
    # Get the recommended movie names and their posters
    names, posters = recommend(selected_movie)
    
    # Create 5 columns to display the recommendations
    cols1 = st.columns(5)

    # Loop through the columns to display each recommended movie's name and poster
    for i in range(5):
        with cols1[i]:
            # Display the movie name as text (instead of header)
            st.text(names[i]) 
            # Display the movie poster image
            st.image(posters[i])
    
    cols2 = st.columns(5)

    for i in range(5,10):
        with cols2[i-5]:
            st.text(names[i])    
            st.image(posters[i])

    cols3 = st.columns(5)

    for i in range(10,15):
        with cols2[i-10]:
            st.text(names[i])    
            st.image(posters[i])

    cols4 = st.columns(5)

    for i in range(15,20):
        with cols2[i-15]:
            st.text(names[i])    
            st.image(posters[i])

    cols5 = st.columns(5)

    for i in range(20,25):
        with cols2[i-20]:
            st.text(names[i])    
            st.image(posters[i])