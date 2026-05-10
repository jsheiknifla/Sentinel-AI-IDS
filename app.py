from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import numpy as np
import os
import random
import time

app = Flask(__name__)

# Load Model Assets
try:
    model = joblib.load('models/ids_model.pkl')
    scaler = joblib.load('models/scaler.pkl')
    encoders = joblib.load('models/encoders.pkl')
    features = joblib.load('models/features.pkl')
except:
    print("Warning: Model files not found. Run train_model.py first.")
    model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    # In a real scenario, this would receive network packet data
    # Here we simulate a packet coming in
    data = request.json
    
    # Mock data if none provided (for testing UI)
    if not data:
        # Create a random feature vector matching the expected input
        # This is for demonstration of the 'real-time' detection
        input_data = []
        for feature in features:
            if feature in encoders:
                val = random.choice(list(range(len(encoders[feature].classes_))))
            else:
                val = random.uniform(0, 100)
            input_data.append(val)
        
        df_input = pd.DataFrame([input_data], columns=features)
    else:
        df_input = pd.DataFrame([data])

    # Scale and Predict
    scaled_data = scaler.transform(df_input)
    prediction = model.predict(scaled_data)[0]
    probabilities = model.predict_proba(scaled_data)[0]
    
    classes = model.classes_
    prob_dict = {classes[i]: float(probabilities[i]) for i in range(len(classes))}
    
    # Alert logic
    alert = prediction != 'normal'
    
    return jsonify({
        'status': 'success',
        'prediction': prediction,
        'alert': alert,
        'confidence': float(np.max(probabilities)),
        'distribution': prob_dict,
        'timestamp': time.strftime('%H:%M:%S')
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
