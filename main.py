"""
SkySense - Main Pipeline

Author: Your Name

Run the complete machine learning pipeline from one file.
"""

from scripts.clean_data import clean_data
from scripts.feature_engineering import feature_engineering
from scripts.train_model import train_models
from scripts.predict import predict_rainfall


def main():

    print("=" * 60)
    print("🌦️ SkySense Weather Analytics Pipeline")
    print("=" * 60)

    print("\n1. Cleaning Dataset...")
    clean_data()

    print("\n2. Feature Engineering...")
    feature_engineering()

    print("\n3. Training Models...")
    train_models()

    print("\n4. Predicting Rainfall...")
    predict_rainfall()

    print("\n🎉 Pipeline Completed Successfully!")


if __name__ == "__main__":
    main()