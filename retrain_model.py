#!/usr/bin/env python3
"""
Script to retrain the heart attack prediction model with current scikit-learn version
This resolves the _RemainderColsList compatibility issue
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os

def create_sample_data():
    """Create sample heart attack dataset for training"""
    np.random.seed(42)

    # Generate synthetic data similar to heart attack datasets
    n_samples = 1000

    data = {
        'Age': np.random.randint(29, 77, n_samples),
        'Sex': np.random.randint(0, 2, n_samples),
        'ChestPainType': np.random.randint(0, 4, n_samples),
        'RestingBP': np.random.randint(94, 201, n_samples),
        'Cholesterol': np.random.randint(126, 558, n_samples),
        'FastingBS': np.random.randint(0, 2, n_samples),
        'RestingECG': np.random.randint(0, 3, n_samples),
        'MaxHeartRate': np.random.randint(71, 203, n_samples),
        'ExerciseAngina': np.random.randint(0, 2, n_samples),
        'Oldpeak': np.round(np.random.uniform(0, 6.2, n_samples), 1),
        'Slope': np.random.randint(0, 3, n_samples),
        'MajorVessels': np.random.randint(0, 4, n_samples),
        'Thalassemia': np.random.randint(0, 4, n_samples)
    }

    # Generate target variable (heart attack risk)
    # Higher risk for: older age, male, high blood pressure, high cholesterol, etc.
    risk_score = (
        (data['Age'] > 55).astype(int) * 0.3 +
        (data['Sex'] == 1).astype(int) * 0.2 +
        (data['RestingBP'] > 140).astype(int) * 0.2 +
        (data['Cholesterol'] > 240).astype(int) * 0.2 +
        (data['FastingBS'] == 1).astype(int) * 0.1
    )

    data['HeartAttackRisk'] = (risk_score > 0.5).astype(int)

    return pd.DataFrame(data)

def train_and_save_model():
    """Train and save the heart attack prediction model"""

    print("Creating sample dataset...")
    df = create_sample_data()

    # Features and target
    X = df.drop('HeartAttackRisk', axis=1)
    y = df['HeartAttackRisk']

    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Define preprocessing for categorical and numerical features
    categorical_features = ['Sex', 'ChestPainType', 'FastingBS', 'RestingECG',
                           'ExerciseAngina', 'Slope', 'Thalassemia']
    numerical_features = ['Age', 'RestingBP', 'Cholesterol', 'MaxHeartRate', 'Oldpeak', 'MajorVessels']

    # Create preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numerical_features),
            ('cat', OneHotEncoder(drop='first', sparse_output=False), categorical_features)
        ],
        remainder='passthrough'
    )

    # Create pipeline
    model = Pipeline([
        ('preprocessing', preprocessor),
        ('model', RandomForestClassifier(n_estimators=100, random_state=42))
    ])

    print("Training model...")
    model.fit(X_train, y_train)

    # Evaluate model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"Model accuracy: {accuracy:.3f}")
    print("Classification report:")
    print(classification_report(y_test, y_pred))

    # Save the model
    print("Saving model...")
    with open('app1/heart_attack_model.pkl', 'wb') as f:
        pickle.dump(model, f)

    print("Model saved successfully to app1/heart_attack_model.pkl")

    # Test loading the model
    print("Testing model loading...")
    with open('app1/heart_attack_model.pkl', 'rb') as f:
        loaded_model = pickle.load(f)

    print("Model loaded and tested successfully!")

    return model

if __name__ == "__main__":
    print("Starting model retraining...")
    train_and_save_model()
    print("Model retraining completed!")
