"""
SkySense - Data Cleaning Script
Author: Your Name
"""

import pandas as pd
from pathlib import Path


def clean_data():

    # Load Dataset
    data_path = Path("../dataset/india_weather.csv")
    df = pd.read_csv(data_path)

    # Convert Date Column
    df["date_of_record"] = pd.to_datetime(df["date_of_record"])

    # Fill Missing Values
    df["min_temp"] = df["min_temp"].fillna(df["min_temp"].median())
    df["max_temp"] = df["max_temp"].fillna(df["max_temp"].median())
    df["wind_speed"] = df["wind_speed"].fillna(df["wind_speed"].median())
    df["air_pressure"] = df["air_pressure"].fillna(df["air_pressure"].median())

    # Remove Duplicate Rows
    df = df.drop_duplicates()

    # Save Cleaned Dataset
    output = Path("../cleaned_data/india_weather_cleaned.csv")
    df.to_csv(output, index=False)

    print("✅ Cleaned Dataset Saved")


if __name__ == "__main__":
    clean_data()