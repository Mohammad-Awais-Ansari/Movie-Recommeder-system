from flask import Flask, render_template, request, jsonify, url_for
import pickle
import pandas as pd
import os

app = Flask(__name__)

# Load the pickled data files
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))
poster_data = pickle.load(open('poster_data_offline.pkl', 'rb'))


# -----------------------
# Function to recommend movies
# -----------------------
def recommend(movie):
    # Find movie index
    movie_index = movies[movies['title'].str.lower() == movie.lower()].index[0]
    distances = similarity[movie_index]

    # Get top 5 similar movies
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended = []
    for i in movies_list:
        movie_id = int(movies.iloc[i[0]].movie_id)
        title = movies.iloc[i[0]].title
        poster_path = poster_data.get(movie_id)

        # ✅ Fix: make sure poster URLs work even if full path is stored
        if poster_path:
            poster_filename = os.path.basename(poster_path)
            poster_url = url_for('static', filename=f'posters/{poster_filename}')
        else:
            poster_url = url_for('static', filename='posters/placeholder.jpg')

        recommended.append({'title': title, 'poster': poster_url})

    return recommended


# -----------------------
# Routes
# -----------------------

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/recommend', methods=['POST'])
def get_recommendation():
    movie_name = request.form.get('movie')
    if movie_name and movie_name.lower() in movies['title'].str.lower().values:
        recs = recommend(movie_name)
        return jsonify(recs)
    else:
        return jsonify([])


@app.route('/suggest', methods=['GET'])
def suggest():
    query = request.args.get('q', '').lower()
    suggestions = movies[movies['title'].str.lower().str.contains(query, na=False)]['title'].tolist()[:10]
    return jsonify(suggestions)


# -----------------------
# Run app
# -----------------------
if __name__ == "__main__":
    app.run(debug=True)
