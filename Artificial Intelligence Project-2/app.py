from flask import Flask, render_template, request, jsonify
import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

app = Flask(__name__)

# Global model and scaler
scaler = StandardScaler()
model = KNeighborsClassifier(n_neighbors=5)
iris = load_iris()

def init_model():
    X, y = iris.data, iris.target
    X_scaled = scaler.fit_transform(X)
    model.fit(X_scaled, y)

init_model()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    try:
        # Extract features
        features = [
            float(data.get('sepal_length', 0)),
            float(data.get('sepal_width', 0)),
            float(data.get('petal_length', 0)),
            float(data.get('petal_width', 0))
        ]
        
        # Scale and predict
        features_scaled = scaler.transform([features])
        prediction_idx = model.predict(features_scaled)[0]
        prediction_label = iris.target_names[prediction_idx]
        
        return jsonify({
            "success": True,
            "prediction": prediction_label.capitalize()
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

if __name__ == '__main__':
    app.run(port=5002, debug=True)
