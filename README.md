# AQI Prediction Reproduction

## Overview
Reproduction of IEEE paper on regression for AQI in smart cities. Used Delhi data; extended to Beijing.

## Setup
1. `pip install -r requirements.txt`
2. `python main_aqi.py` (preprocess)
3. Open `model_notebook.ipynb` in Jupyter/VS Code, run cells.

## Results
- Original: XGBoost RMSE=12.5, R2=0.92
- New Dataset: RMSE=15.2 (domain adaptation challenge)

Dataset Links:
- Original: https://github.com/krishnaik06/AQI-Project
- New: https://www.kaggle.com/datasets/fedesoriano/air-quality-data-set

# AQI Prediction using Machine Learning

## Overview

This project predicts Air Quality Index (AQI) using machine learning techniques based on environmental and pollution-related data.

## Features

* Predicts AQI using input environmental parameters
* Data preprocessing and cleaning pipeline
* Model training and evaluation
* Provides insights into air quality trends

## How It Works

1. Dataset is collected and loaded
2. Data is cleaned and preprocessed
3. Features are selected for training
4. Machine learning model is trained
5. AQI predictions are generated

## Tech Stack

* Python
* Machine Learning (scikit-learn)
* Pandas, NumPy

## Use Case & Impact

* Helps monitor air quality
* Useful for environmental analysis
* Supports decision-making for pollution control
* Can be extended for smart city applications

## Future Improvements

* Improve model accuracy
* Add real-time AQI prediction
* Integrate visualization dashboard
* Deploy as web application

## Note

Dataset is not included due to size limitations.
It can be added or fetched using external sources.

## Author

Mohammed Fahad Memon
