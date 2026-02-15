# src/ml_yield_prediction.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error
import os

# -------------------------
# Paths
# -------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "cleaned", "cropwise_agriculture_data.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "cleaned", "ml_yield_predictions.csv")
IMAGE_PATH = os.path.join(BASE_DIR, "data", "cleaned", "yield_prediction_plot.png")

print("Loading dataset...")

# -------------------------
# Load Dataset
# -------------------------
try:
    df = pd.read_csv(DATA_PATH)
    print(f"Dataset loaded successfully. Shape: {df.shape}")
except FileNotFoundError:
    print(f"File not found: {DATA_PATH}")
    exit()

# -------------------------
# Flexible Column Handling
# -------------------------
df.columns = [col.strip().lower() for col in df.columns]

col_map = {
    'year': None,
    'state_name': None,
    'district_name': None,
    'crop': None,
    'area': None,
    'production': None,
    'yield': None
}

for col in df.columns:
    if 'year' in col:
        col_map['year'] = col
    elif 'state' in col:
        col_map['state_name'] = col
    elif 'dist' in col or 'district' in col:
        col_map['district_name'] = col
    elif 'crop' in col:
        col_map['crop'] = col
    elif 'area' in col:
        col_map['area'] = col
    elif 'production' in col:
        col_map['production'] = col
    elif 'yield' in col:
        col_map['yield'] = col

missing_cols = [k for k, v in col_map.items() if v is None]
if missing_cols:
    print(f"Missing required columns: {missing_cols}")
    exit()

print("Required columns identified:", col_map)

# -------------------------
# Preprocessing
# -------------------------
print("Preprocessing data...")

df[col_map['area']] = df[col_map['area']].fillna(0)
df[col_map['production']] = df[col_map['production']].fillna(0)
df[col_map['yield']] = df[col_map['yield']].fillna(0)

le_state = LabelEncoder()
le_crop = LabelEncoder()

df['state_enc'] = le_state.fit_transform(df[col_map['state_name']])
df['crop_enc'] = le_crop.fit_transform(df[col_map['crop']])

# -------------------------
# Features & Target
# -------------------------
X = df[[col_map['year'], 'state_enc', 'crop_enc',
        col_map['area'], col_map['production']]]
y = df[col_map['yield']]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------
# Train Model
# -------------------------
print("Training RandomForestRegressor model...")
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
print("Model training completed.")

# -------------------------
# Prediction
# -------------------------
print("Predicting yields...")

df['predicted_yield'] = rf.predict(X)

y_pred_test = rf.predict(X_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
print(f"Test RMSE: {rmse:.2f} kg/ha")

df['expected_yield'] = df['predicted_yield'] * 1.05

# -------------------------
# Visualization
# -------------------------
print("Generating prediction plot...")

plt.figure()
plt.scatter(y_test, y_pred_test)
plt.xlabel("Actual Yield")
plt.ylabel("Predicted Yield")
plt.title("Actual vs Predicted Yield")
plt.tight_layout()
plt.savefig(IMAGE_PATH)
plt.close()

print(f"Plot saved at: {IMAGE_PATH}")

# -------------------------
# Export for Power BI
# -------------------------
print(f"Exporting predictions to CSV: {OUTPUT_PATH}")

df_export = df[[col_map['state_name'],
                col_map['crop'],
                col_map['yield'],
                'predicted_yield',
                'expected_yield']].copy()

df_export = df_export.rename(
    columns={col_map['yield']: 'actual_yield'}
)

df_export.to_csv(OUTPUT_PATH, index=False)

print("CSV exported successfully. Ready to load into Power BI.")
