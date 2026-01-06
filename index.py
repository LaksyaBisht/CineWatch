from flask import Flask, request, jsonify
import pickle
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  

def fetch_movie_details(movie_id):
    try:
        # API key for The Movie Database (TMDb)
        api_key = '6dcad31867b94db75f218de40696d097'
        # Request movie details by movie ID from TMDb API
        response = requests.get(f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US')
        data = response.json()

        poster = f"https://image.tmdb.org/t/p/w500/{data['poster_path']}" if 'poster_path' in data and data['poster_path'] else None
        imdb_url = f"https://www.imdb.com/title/{data['imdb_id']}/" if 'imdb_id' in data and data['imdb_id'] else None
        
        return {"poster": poster, "imdb_url": imdb_url}
    except Exception as e:
        print(f"Error fetching movie details: {e}")
        return {"poster": None, "imdb_url": None}
        return None
    
@app.route('/recommend', methods=['GET'])
def recommend():
    # Get the selected movie from the request parameters
    selected_movie = request.args.get('movie')
    if not selected_movie:
        return jsonify({"error": "No movie provided"}), 400
    try:
        # Find the index of the movie in the movies list
        movie_index = movies_list[movies_list['title'] == selected_movie].index[0]
        
        # Get similarity values for the selected movie
        distances = similarity[movie_index]
        
        # Get the top 20 most similar movies (excluding the selected movie)
        movies = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:21]

        recommendations = []
        for i in movies:
            # Get the movie ID from the list
            movie_id = movies_list.iloc[i[0]].movie_id
            details = fetch_movie_details(movie_id)

            recommendations.append({
                "poster": details["poster"],
                "imdb_url": details["imdb_url"]
            })
        
        # Get the poster for the selected movie
        selected_movie_details = fetch_movie_details(movies_list.iloc[movie_index].movie_id)
        
        # Return the selected movie and the recommendations as a JSON response
        return jsonify({
            "selected_movie": {
                "poster": selected_movie_details["poster"],
                "imdb_url": selected_movie_details["imdb_url"]
            },
            "recommendations": recommendations
        })
    except Exception as e:
        # Return an error response if something goes wrong
        return jsonify({"error": str(e)}), 500

@app.route('/autocomplete', methods=['GET'])
def autocomplete():
    # Get the query string from the request
    query = request.args.get('query', '').lower()
    
    # Search for movie titles that match the query (case insensitive)
    suggestions = movies_list[movies_list['title'].str.lower().str.contains(query)]['title'].tolist()
    
    # Return the suggestions as a JSON response
    return jsonify(suggestions)

if __name__ == '__main__':
    # Load pre-trained models and data (similarity matrix and movie list)
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    movies_list = pickle.load(open('movies.pkl', 'rb'))

    # Start the Flask server
    app.run(debug=True)
