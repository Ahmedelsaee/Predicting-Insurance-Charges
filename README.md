# Medical Insurance Charges Prediction

This project aims to predict **Medical Insurance Charges** based on personal and lifestyle attributes using Machine Learning.
The model helps estimate insurance costs given user information such as age, BMI, smoking status, and region.

The system is built as a complete end-to-end ML application, including:

- Data preprocessing.
- Model training and evaluation.
- Hyperparameter tuning.
- Deployment using Flask REST API.

## Overview
1) The notebook includes:
- Data loading and preprocessing 
- Data Analysis and Exploratory.   
- Model training   
- Model evaluation and performance metrics 
2) Backend: 
- **Flask API** serving a trained ML model. 
3) Frontend: 
- **Streamlit GUI** for interactive user input.


## Features
- Predict medical insurance charges based on client details:
  - Age.
  - Bmi.
  - Children.
  - Smoker.

- Returns the predicted Medical Insurance Charges.
- User-friendly interactive GUI.

## Hyperparameter Tuning

To improve generalization and reduce overfitting, hyperparameter tuning was applied to the XGBoost model.

Tuning strategy:
Controlled tree depth and learning rate

- Tuned parameters include:
1) n_estimators
2) max_depth
3) learning_rate

This process significantly improved the model’s generalization performance on unseen data

## Model Details
- **Libraries:** Numpy, pandas, Matplotlib, Seaborn, Sklearn, xgboost, mlflow.
- **Metrics:**  Mean Squate Error, Root Mean Squared Error, Model Score (R2 score) .
- **Selected Model:** XGBRegressor
- **Training R² Score:** ~ 0.85
- **Testing R² Score:** ~ 0.89
- **Mean Square Error (MSE):** 19620021.215
- **Root Mean Squared Error (RMSE):** 4429.449

## Results After Tuning
The model achieved good performance and returns the predicted Medical Insurance Charges.
