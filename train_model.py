import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler
import joblib
import os
from preprocess import generate_synthetic_data, preprocess_data

def train():
    # 1. Load Data
    if not os.path.exists('data/kdd_train.csv'):
        print("Dataset not found. Generating synthetic data...")
        df = generate_synthetic_data(5000)
    else:
        df = pd.read_csv('data/kdd_train.csv')

    # 2. Preprocess
    df_processed, encoders = preprocess_data(df)
    
    X = df_processed.drop('attack_class', axis=1)
    y = df_processed['attack_class']
    
    # 3. Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 4. Scale
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 5. Train Model
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    # 6. Evaluate
    y_pred = model.predict(X_test_scaled)
    print("\nModel Evaluation:")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # 7. Save Model and Assets
    if not os.path.exists('models'):
        os.makedirs('models')
        
    joblib.dump(model, 'models/ids_model.pkl')
    joblib.dump(scaler, 'models/scaler.pkl')
    joblib.dump(encoders, 'models/encoders.pkl')
    joblib.dump(X.columns.tolist(), 'models/features.pkl')
    
    print("\nModel and assets saved to 'models/' directory.")

if __name__ == "__main__":
    train()
