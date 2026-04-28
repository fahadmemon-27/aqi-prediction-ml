import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import os
import joblib

# Data Collection
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)
csv_url = 'https://raw.githubusercontent.com/krishnaik06/AQI-Project/master/Data/Real-Data/Real_Combine.csv'
try:
    df = pd.read_csv(csv_url)
    df.to_csv(os.path.join(data_dir, 'raw_delhi_aqi.csv'), index=False)
    print("Data collected: Shape", df.shape)
except Exception as e:
    print(f"Error downloading data: {e}")
    exit()

# Preprocessing
print("Columns:", df.columns.tolist())
features = ['T', 'TM', 'Tm', 'SLP', 'H', 'VV', 'V', 'VM']
if 'PM 2.5' in df.columns:
    df.rename(columns={'PM 2.5': 'AQI'}, inplace=True)  # Use PM 2.5 as AQI
else:
    print("Error: 'PM 2.5' not found.")
    exit()
features = [col for col in features if col in df.columns]
if not features:
    print("Error: No features found.")
    exit()
df = df[features + ['AQI']].dropna()
scaler = StandardScaler()
df[features] = scaler.fit_transform(df[features])
df.to_csv(os.path.join(data_dir, 'cleaned_delhi_aqi.csv'), index=False)
print("Cleaned shape:", df.shape)
print(df.head())
joblib.dump(scaler, os.path.join(data_dir, 'scaler.pkl'))