"""
SkySense - Rainfall Prediction Script
"""

import warnings
warnings.filterwarnings("ignore")

from pathlib import Path
import pandas as pd
import joblib


def predict_rainfall():

    BASE_DIR = Path(__file__).resolve().parent.parent

    model_path = BASE_DIR / "models" / "rainfall_prediction_model.pkl"
    data_path = BASE_DIR / "cleaned_data" / "weather_ml_dataset.csv"
    report_path = BASE_DIR / "reports"

    # Load Model
    model = joblib.load(model_path)
    print("✅ Model Loaded Successfully")

    # Load Dataset
    df = pd.read_csv(data_path)
    print("✅ Dataset Loaded Successfully")

    # Remove rows where rainfall is missing
    df = df.dropna(subset=["rainfall"])

    # Remove text month column (same as training)
    if "month" in df.columns:
        df = df.drop(columns=["month"])

    # Features
    X = df.drop(columns=["rainfall"])

    # Prediction
    predictions = model.predict(X)

    # Results
    result = df.copy()
    result["Predicted_Rainfall"] = predictions

    # Save
    report_path.mkdir(exist_ok=True)

    output_file = report_path / "sample_predictions.csv"

    result.to_csv(output_file, index=False)

    print("\n✅ Predictions Generated Successfully")
    print(f"✅ Saved to: {output_file}")

    print("\nFirst 10 Predictions:")
    print(result.head(10))


if __name__ == "__main__":
    predict_rainfall()