# 🌦️ SkySense

<h3 align="center">
Machine Learning Based Rainfall Prediction & Weather Analytics Dashboard
</h3>

<p align="center">
An End-to-End Data Analytics & Machine Learning Project built using Python, Scikit-Learn, XGBoost and Power BI.
</p>

---

## 🚀 Project Overview

**SkySense** is an End-to-End Weather Analytics and Machine Learning project developed to analyze Indian weather data and predict rainfall using multiple Machine Learning algorithms.

The project covers the complete data analytics pipeline:

- 📥 Data Collection
- 🧹 Data Cleaning
- 📊 Exploratory Data Analysis (EDA)
- ⚙️ Feature Engineering
- 🤖 Machine Learning Model Training
- 📈 Rainfall Prediction
- 📉 Model Evaluation
- 📊 Interactive Power BI Dashboards

---

# 📸 Dashboard Preview

## 🌦 Weather Analytics Dashboard

<p align="center">
<img src="images/weather_dashboard.png" width="100%">
</p>

---

## 🤖 Machine Learning Rainfall Prediction Dashboard

<p align="center">
<img src="images/ml_dashboard.png" width="100%">
</p>

---

# 🔄 Project Pipeline

```text
Raw Weather Dataset
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Feature Engineering
        │
        ▼
Machine Learning Model Training
        │
        ▼
Rainfall Prediction
        │
        ▼
Power BI Dashboard
```

---

# ✨ Features

- ✅ End-to-End Machine Learning Pipeline
- ✅ Weather Data Cleaning
- ✅ Exploratory Data Analysis
- ✅ Feature Engineering
- ✅ Rainfall Prediction
- ✅ Multiple ML Models Comparison
- ✅ Interactive Power BI Dashboards
- ✅ KPI Cards
- ✅ Dynamic Filters
- ✅ State-wise Weather Analysis
- ✅ Seasonal Rainfall Analysis
- ✅ Model Performance Comparison

---

# 🛠️ Tech Stack

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Scikit-Learn
- XGBoost
- Joblib
- Matplotlib
- Seaborn

### Visualization

- Microsoft Power BI

### Development Tools

- VS Code
- Jupyter Notebook
- Git
- GitHub

---

# 🤖 Machine Learning Models

The following regression models were trained and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

---

# 📈 Evaluation Metrics

The models were evaluated using:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Square Error)
- R² Score

---

# 📂 Project Structure

```text
SkySense
│
├── cleaned_data
│   ├── district_mapping.csv
│   ├── season_mapping.csv
│   ├── state_mapping.csv
│   └── station_name_mapping.csv
│
├── dataset
│
├── images
│   ├── weather_dashboard.png
│   └── ml_dashboard.png
│
├── models
│
├── notebooks
│   ├── 01_Data_Cleaning.ipynb
│   ├── 02_EDA.ipynb
│   ├── 03_Feature_Engineering.ipynb
│   └── 04_Model_Training.ipynb
│
├── powerbi
│   ├── SkySense.pbix
│   └── ML Rainfall Prediction.pbix
│
├── reports
│   └── model_comparison.csv
│
├── scripts
│   ├── clean_data.py
│   ├── feature_engineering.py
│   ├── train_model.py
│   └── predict.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📥 Dataset

The original dataset is not included in this repository because it exceeds GitHub's file size limit.

## Download Dataset

📦 Google Drive

https://drive.google.com/file/d/1E7UX_n57kilHtsH_coJEPTwrrnVN0842/view?usp=drive_link

---

## Dataset Setup

1. Download the ZIP file.
2. Extract the ZIP file.
3. Copy the dataset into the following folder:

```text
dataset/
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/shivamakashproj/SkySense.git
```

Move into the project

```bash
cd SkySense
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

### Step 1 — Data Cleaning

```bash
python scripts/clean_data.py
```

---

### Step 2 — Feature Engineering

```bash
python scripts/feature_engineering.py
```

---

### Step 3 — Train Machine Learning Models

```bash
python scripts/train_model.py
```

---

### Step 4 — Generate Predictions

```bash
python scripts/predict.py
```

---

# ⚙️ Auto Generated Files

Running the pipeline automatically creates:

```
cleaned_data/
│
├── india_weather_cleaned.csv
└── weather_ml_dataset.csv

models/
│
└── rainfall_prediction_model.pkl

reports/
│
├── model_comparison.csv
└── sample_predictions.csv
```

---

# 📊 Power BI Dashboards

### Dashboard 1

- Weather Analytics
- KPI Cards
- Rainfall Trends
- Temperature Analysis
- Seasonal Analysis

---

### Dashboard 2

- Machine Learning Dashboard
- Model Comparison
- MAE Comparison
- RMSE Comparison
- R² Comparison
- Rainfall Prediction

---

# 🚀 Future Improvements

- Live Weather API Integration
- Streamlit Web Application
- Azure Cloud Deployment
- Time Series Forecasting
- Deep Learning Models
- Real-Time Dashboard

---

# 👨‍💻 Author

### Shivam

GitHub

https://github.com/shivamakashproj

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

It really helps and motivates future development.

---

<h3 align="center">
⭐ Thank you for visiting SkySense ⭐
</h3>
