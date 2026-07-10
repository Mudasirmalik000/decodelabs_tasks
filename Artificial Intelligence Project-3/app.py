from flask import Flask, request, jsonify, render_template
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

app = Flask(__name__)

# Load the dataset at startup
DATA_PATH = "raw_skills.csv"
if os.path.exists(DATA_PATH):
    df_catalog = pd.read_csv(DATA_PATH)
else:
    df_catalog = pd.DataFrame(columns=["Job Role", "Skills"])

@app.route('/')
def home():
    all_skills = set()
    for skills_str in df_catalog['Skills']:
        for skill in skills_str.split(','):
            all_skills.add(skill.strip())
    sorted_skills = sorted(list(all_skills))
    return render_template('index.html', available_skills=sorted_skills)

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.get_json()
    user_skills = data.get('skills', '')
    
    if not user_skills.strip():
        return jsonify({'error': 'Please provide some skills.'}), 400

    # Append user profile to catalog
    user_row = pd.DataFrame([{"Job Role": "User Profile", "Skills": user_skills}])
    df_combined = pd.concat([df_catalog, user_row], ignore_index=True)
    
    # Vector Mapping
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(df_combined['Skills'])
    
    # Similarity Scoring
    user_vector = tfidf_matrix[-1]
    item_vectors = tfidf_matrix[:-1]
    cosine_scores = cosine_similarity(user_vector, item_vectors).flatten()
    
    # Sorting and Filtering
    df_catalog_temp = df_catalog.copy()
    df_catalog_temp['Score'] = cosine_scores
    
    df_sorted = df_catalog_temp.sort_values(by='Score', ascending=False)
    
    # Format Top 3 results
    top_n = 3
    results = []
    for index, row in df_sorted.head(top_n).iterrows():
        percentage = round(row['Score'] * 100, 1)
        results.append({
            'role': row['Job Role'],
            'matched_skills': row['Skills'],
            'score': percentage
        })
        
    return jsonify({'recommendations': results})

if __name__ == '__main__':
    app.run(debug=True)
