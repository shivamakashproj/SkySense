"""
SkySense - Model Training Script
Author: Your Name
"""

import warnings
warnings.filterwarnings("ignore")

from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


def evaluate_model(name, y_true, y_pred):

    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)
    print(f"MAE  : {mae:.4f}")
    print(f"RMSE : {rmse:.4f}")
    print(f"R²   : {r2:.4f}")

    return mae, rmse, r2


def train_models():

    # -------------------------------------------------
    # Project Paths
    # -------------------------------------------------

    BASE_DIR = Path(__file__).resolve().parent.parent

    data_path = BASE_DIR / "cleaned_data" / "weather_ml_dataset.csv"
    model_dir = BASE_DIR / "models"
    report_dir = BASE_DIR / "reports"

    model_dir.mkdir(exist_ok=True)
    report_dir.mkdir(exist_ok=True)

    # -------------------------------------------------
    # Load Dataset
    # -------------------------------------------------

    print("Loading Dataset...")

    df = pd.read_csv(data_path)

    df = df.dropna(subset=["rainfall"])

    # Remove text month column
    if "month" in df.columns:
        df = df.drop(columns=["month"])

    X = df.drop(columns=["rainfall"])
    y = df["rainfall"]

    print("\nDataset Shape :", df.shape)
    print("Features :", X.shape[1])

    print("\nColumns Used:")
    print(list(X.columns))

    # -------------------------------------------------
    # Train/Test Split
    # -------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=42),
        "Random Forest": RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            n_jobs=-1
        ),
        "XGBoost": XGBRegressor(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=6,
            random_state=42,
            n_jobs=-1
        )
    }

    results = []

    best_model = None
    best_score = -999

    # -------------------------------------------------
    # Train Models
    # -------------------------------------------------

    for name, model in models.items():

        print(f"\nTraining {name}...")

        model.fit(X_train, y_train)

        pred = model.predict(X_test)

        mae, rmse, r2 = evaluate_model(
            name,
            y_test,
            pred
        )

        results.append([name, mae, rmse, r2])

        if r2 > best_score:
            best_score = r2
            best_model = model

    # -------------------------------------------------
    # Save Comparison
    # -------------------------------------------------

    comparison = pd.DataFrame(
        results,
        columns=["Model", "MAE", "RMSE", "R2"]
    )

    comparison.to_csv(
        report_dir / "model_comparison.csv",
        index=False
    )

    # -------------------------------------------------
    # Save Best Model
    # -------------------------------------------------

    model_file = model_dir / "rainfall_prediction_model.pkl"

    joblib.dump(best_model, model_file)

    print("\n" + "=" * 60)
    print("TRAINING COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print("\nBest Model Saved:")
    print(model_file)

    print("\nComparison Report Saved:")
    print(report_dir / "model_comparison.csv")


if __name__ == "__main__":
    train_models()