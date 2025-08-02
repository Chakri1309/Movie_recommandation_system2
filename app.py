from flask import Flask, render_template, request
import pickle
import difflib

app = Flask(__name__)

with open('movie_recommendation_model.pkl', 'rb') as f:
    movie_data = pickle.load(f)
with open('movie_recommendation_vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)
with open('movie_recommendation_top_similar.pkl', 'rb') as f:
    top_similar_movies = pickle.load(f)
movie_titles = movie_data['title'].tolist()

def get_recommendations(movie_name, top_n=10):
    matches = difflib.get_close_matches(movie_name, movie_titles)
    if not matches:
        return []
    close_match = matches[0]
    movie_index = movie_data[movie_data.title == close_match].index[0]
    similarity_scores = list(enumerate(top_similar_movies[movie_index]))
    sorted_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
    recommendations = [movie_data.iloc[i[0]]['title'] for i in sorted_scores[1:top_n+1]]
    return recommendations

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend_route():
    movie_name = request.form['movie_name']
    recommendations = get_recommendations(movie_name)
    return render_template('index.html', movie_name=movie_name, recommendations=recommendations)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
