#!/usr/bin/env python3
"""
House Price Prediction - Prototype CLI App
==========================================
A simple command-line interface to predict house prices using the trained model.
Run: python predict.py
"""

from pathlib import Path

import pandas as pd
import joblib

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = PROJECT_ROOT / 'models'

FEATURE_ORDER = [
    'MedInc',
    'HouseAge',
    'AveRooms',
    'AveBedrms',
    'Population',
    'AveOccup',
    'Latitude',
    'Longitude',
]

# Load the trained model and scaler
def load_model():
    """Load the saved model and scaler from the project models directory."""
    model_path = MODEL_DIR / 'best_model.pkl'
    scaler_path = MODEL_DIR / 'scaler.pkl'

    if not model_path.exists() or not scaler_path.exists():
        print("❌ Model files not found. Please run the notebook first to train and save the model.")
        return None, None

    try:
        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        return model, scaler
    except (FileNotFoundError, OSError):
        print("❌ Model files could not be loaded. Please run the notebook first to train and save the model.")
        return None, None

# Feature descriptions for user input
FEATURE_INFO = {
    'MedInc': ('Median income in block (in tens of thousands)', 0.5, 15.0, 3.87),
    'HouseAge': ('Median house age in block (years)', 1.0, 52.0, 28.6),
    'AveRooms': ('Average rooms per household', 0.5, 140.0, 5.43),
    'AveBedrms': ('Average bedrooms per household', 0.3, 35.0, 1.10),
    'Population': ('Block population', 3.0, 35682.0, 1425.5),
    'AveOccup': ('Average household occupancy', 0.5, 1200.0, 3.07),
    'Latitude': ('Latitude', 32.5, 42.0, 35.6),
    'Longitude': ('Longitude', -124.5, -114.0, -119.6),
}

def get_user_input():
    """Get house features from user input"""
    print("\n" + "="*60)
    print("🏠 HOUSE PRICE PREDICTION")
    print("="*60)
    print("Enter the following features (press Enter for default values):\n")

    features = {}
    for feature, (desc, min_val, max_val, default) in FEATURE_INFO.items():
        while True:
            try:
                user_input = input(f"{feature} ({desc})\n  Range: [{min_val}, {max_val}], Default: {default}: ").strip()
                if user_input == '':
                    value = default
                else:
                    value = float(user_input)
                    if value < min_val or value > max_val:
                        print(f"  ⚠️  Value out of range. Please enter a value between {min_val} and {max_val}")
                        continue
                features[feature] = value
                break
            except ValueError:
                print("  ⚠️  Please enter a valid number")

    return features

def predict_price(model, features):
    """Make a prediction using the model with the project's feature order."""
    ordered_features = {feature: float(features.get(feature, default)) for feature, (_, _, _, default) in FEATURE_INFO.items()}
    feature_df = pd.DataFrame([ordered_features], columns=FEATURE_ORDER)

    prediction = model.predict(feature_df)[0]
    price_dollars = float(prediction) * 100000
    return price_dollars

def main():
    print("🏠 House Price Prediction - Prototype App")
    print("Loading model...")

    model, scaler = load_model()
    if model is None:
        return

    print("✅ Model loaded successfully!")

    while True:
        features = get_user_input()

        print("\n" + "-"*40)
        print("📊 Input Summary:")
        for k, v in features.items():
            print(f"  {k}: {v}")
        print("-"*40)

        price = predict_price(model, features)

        print(f"\n💰 PREDICTED HOUSE PRICE: ${price:,.0f}")
        print(f"   (Model prediction: ${price/100000:.2f} in $100k units)")

        # Confidence interval (rough estimate based on RMSE)
        rmse = 0.55  # Approximate RMSE from Random Forest in $100k units
        lower = (price/100000 - 1.96*rmse) * 100000
        upper = (price/100000 + 1.96*rmse) * 100000
        print(f"   95% Confidence Interval: ${lower:,.0f} - ${upper:,.0f}")

        again = input("\n🔄 Predict another house? (y/n): ").strip().lower()
        if again != 'y':
            break

    print("\n👋 Thank you for using House Price Predictor!")

if __name__ == "__main__":
    main()