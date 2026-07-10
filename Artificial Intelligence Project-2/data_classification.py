import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix

def main():
    print("==========================================================")
    print("Project 2: Data Classification Using AI (Supervised Learning)")
    print("==========================================================\n")

    # Step 1: Data Loading
    print("[1/5] Loading Iris Dataset...")
    iris = load_iris()
    X, y = iris.data, iris.target
    print(f"      - Dataset Shape: {X.shape} (Samples: {X.shape[0]}, Features: {X.shape[1]})")
    print(f"      - Target Classes: {iris.target_names}\n")

    # Step 2: Feature Scaling / Normalization
    print("[2/5] Applying Feature Scaling (StandardScaler)...")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    print("      - Features normalized (Mean ~ 0, Variance ~ 1).\n")

    # Step 3: Structural Split
    print("[3/5] Splitting Data into Training and Test Sets...")
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.20, random_state=42, stratify=y)
    print(f"      - Training Set Size: {X_train.shape[0]}")
    print(f"      - Test Set Size: {X_test.shape[0]}\n")

    # Step 4: Algorithmic Training
    print("[4/5] Training K-Nearest Neighbors Classifier (K=5)...")
    model = KNeighborsClassifier(n_neighbors=5)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print("      - Model successfully fitted and predictions generated.\n")

    # Step 5: Validation & Metrics Evaluation
    print("[5/5] Evaluating Validation Metrics...\n")
    print("--- Confusion Matrix ---")
    print(confusion_matrix(y_test, predictions))
    
    print("\n--- Classification Performance Report ---")
    print(classification_report(y_test, predictions, target_names=iris.target_names))

if __name__ == "__main__":
    main()
