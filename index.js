document.getElementById("recommendBtn").addEventListener("click", async () => {
    const movieName = document.getElementById("movieInput").value;
    if (!movieName) {
        alert("Please enter a movie name");
        return;
    }
    try {
        // Send a GET request to the Flask backend for recommendations
        const response = await fetch(`http://127.0.0.1:5000/recommend?movie=${encodeURIComponent(movieName)}`);
        const data = await response.json(); // Parse the JSON response

        // Update the frontend with the movie recommendations
        const movieResult = document.getElementById("movieResult");
        movieResult.innerHTML = `
            <div class="movie-card">
                <a href = "${data.selected_movie.imdb_url}" target="_blank">
                    <img src="${data.selected_movie.poster}" alt="Error loading" />
                </a>
            </div>
        `;

        const recommendations = document.getElementById("recommendations");
        recommendations.innerHTML = "";
        data.recommendations.forEach(movie => {
            recommendations.innerHTML += `
                <div class="movie-card">
                    <a href="${movie.imdb_url}" target="_blank">
                        <img src="${movie.poster}" alt="${movie.title}" />
                    </a>
                </div>
            `;
        });
    } catch (error) {
        console.error("Error fetching recommendations:", error);
        alert("Failed to fetch movie recommendations.");
    }
});

// Function to fetch movie suggestions as the user types
document.getElementById("movieInput").addEventListener("input", async (e) => {
    
    const query = e.target.value;
    if (query.length >= 2)
        await fetchSuggestions(query);
    else
        toggleSuggestions(false);
});

async function fetchSuggestions(query) {
    const suggestionsBox = document.getElementById("suggestions");
    suggestionsBox.innerHTML = ""; // Clear existing suggestions

    try {
        const response = await fetch(`http://127.0.0.1:5000/autocomplete?query=${query}`);
        const suggestions = await response.json();

        if (suggestions.length > 0) {
            toggleSuggestions(true); // Show suggestions if there are results
        } else {
            toggleSuggestions(false); // Hide suggestions if no results
        }
    
        suggestions.forEach(movie => {
            const listItem = document.createElement("li");
            listItem.textContent = movie;
            listItem.onclick = () => selectMovie(movie);
            suggestionsBox.appendChild(listItem);
        });
    } catch (error) {
        console.error("Error fetching suggestions:", error);
    }
}

// Function to handle the selection of a suggestion
function selectMovie(movie) {
    document.getElementById("movieInput").value = movie;
    document.getElementById("suggestions").innerHTML = ""; // Clear suggestions
    toggleSuggestions(false); // Hide suggestions after selecting a movie
}


function toggleSuggestions(show) {
    const suggestionsBox = document.getElementById("suggestions");
    if (show) {
        suggestionsBox.classList.remove("hidden"); // Show the suggestions
    } else {
        suggestionsBox.classList.add("hidden"); // Hide the suggestions
    }
}