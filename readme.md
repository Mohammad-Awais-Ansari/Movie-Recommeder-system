# 🎬 Movie Recommendation System (Flask + Machine Learning)

This project is a **content-based movie recommendation system** built using **Flask**, **Pandas**, and **Pickle**.  
It recommends similar movies based on a user-selected movie title and displays their posters dynamically.

---

## 📂 Project Structure

Movie Recommendation System/
│
├── app.py # Main Flask application
├── movie_dict.pkl # Movie dataset (titles, genres, etc.)
├── similarity.pkl # Precomputed similarity matrix
├── poster_data_offline.pkl # Poster image paths (offline data)
│
├── templates/
│ └── index.html # Frontend UI
│
└── static/
└── posters/ # Movie posters (jpg/png)
├── avatar.jpg
├── titanic.jpg
├── ironman.jpg
├── placeholder.jpg

💡 How It Works

1. The user selects or types a movie name.

2. Flask finds the movie index in the dataset (movie_dict.pkl).

3. Using the similarity.pkl matrix, it calculates top 5 similar movies.

4. Poster images are loaded from /static/posters/.

5. The results are returned as JSON and rendered dynamically using JavaScript.