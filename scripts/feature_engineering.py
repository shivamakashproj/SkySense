"""
SkySense - Feature Engineering Script
Author: Your Name
"""

import pandas as pd
from pathlib import Path
from sklearn.preprocessing import LabelEncoder


def feature_engineering():

    # Load Cleaned Dataset
    data_path = Path("../cleaned_data/india_weather_cleaned.csv")
    df = pd.read_csv(data_path)

    # Convert Date Column
    df["date_of_record"] = pd.to_datetime(df["date_of_record"])

    # Date Features
    df["Year"] = df["date_of_record"].dt.year
    df["Month"] = df["date_of_record"].dt.month
    df["Day"] = df["date_of_record"].dt.day
    df["DayOfWeek"] = df["date_of_record"].dt.dayofweek
    df["Quarter"] = df["date_of_record"].dt.quarter

    # Encode Categorical Columns
    encoder = LabelEncoder()

    categorical_cols = [
        "season",
        "station_name",
        "state",
        "district"
    ]

    for col in categorical_cols:
        original_values = df[col].astype(str)
        encoded_values = encoder.fit_transform(original_values)
        df[col] = encoded_values
        
        # Create a mapping dataframe and save it for Power BI
        mapping_df = pd.DataFrame({
            f'{col}_id': encoded_values,
            f'{col}_name': original_values
        }).drop_duplicates().sort_values(f'{col}_id')
        
        mapping_path = Path(f"../cleaned_data/{col}_mapping.csv")
        mapping_df.to_csv(mapping_path, index=False)

    # Remove Unnecessary Columns
    df.drop(columns=["date_of_record", "month"], inplace=True)

    # Save ML Dataset
    output = Path("../cleaned_data/weather_ml_dataset.csv")
    df.to_csv(output, index=False)

    print("Feature Engineering Completed")


if __name__ == "__main__":
    feature_engineering()