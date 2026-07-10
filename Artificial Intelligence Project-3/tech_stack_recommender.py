import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def main():
    print("==========================================================")
    print("Project 3: AI Recommendation Logic (Tech Stack Recommender)")
    print("==========================================================\n")

    # Step 1: Ingestion
    print("[1/4] Ingesting Data Catalog...")
    try:
        df = pd.read_csv("raw_skills.csv")
    except FileNotFoundError:
        print("Error: raw_skills.csv not found.")
        return

    print("      - Dataset loaded successfully.\n")
    
    print("Please enter 3 technical skills or interests separated by commas.")
    print("Example: Python, Cloud Computing, Automation")
    user_input = input("You: ")
    
    if not user_input.strip():
        print("Error: No input provided.")
        return

    # Add user profile to the end of the dataframe for vectorization
    user_row = pd.DataFrame([{"Job Role": "User Profile", "Skills": user_input}])
    df_combined = pd.concat([df, user_row], ignore_index=True)

    # Step 2: Scoring (Vector Mapping)
    print("\n[2/4] Mapping Vectors (TF-IDF Weighting)...")
    vectorizer = TfidfVectorizer()
    # Fit and transform all skills (both items and user profile) into the shared vocabulary space
    tfidf_matrix = vectorizer.fit_transform(df_combined['Skills'])
    
    # Step 3: Similarity Logic
    print("[3/4] Calculating Cosine Similarity...")
    # The last vector is our user profile
    user_vector = tfidf_matrix[-1]
    # The rest are the item vectors
    item_vectors = tfidf_matrix[:-1]
    
    # Calculate cosine similarity between the user vector and all item vectors
    cosine_scores = cosine_similarity(user_vector, item_vectors).flatten()
    
    # Add the scores back to our original dataframe
    df['Similarity Score'] = cosine_scores

    # Step 4: Sorting & Filtering
    print("[4/4] Filtering and Ranking Results...\n")
    # Sort by score descending
    df_sorted = df.sort_values(by='Similarity Score', ascending=False)
    
    # Output the Top-N List
    top_n = 3
    print("==========================================================")
    print(f"               TOP {top_n} RECOMMENDED CAREER PATHS              ")
    print("==========================================================")
    
    for index, row in df_sorted.head(top_n).iterrows():
        score_percentage = round(row['Similarity Score'] * 100, 2)
        print(f"Match: {score_percentage}% | Role: {row['Job Role']}")
        print(f"Matched Skills: {row['Skills']}")
        print("-" * 58)

if __name__ == "__main__":
    main()
