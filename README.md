# Student Performance Prediction

## Project Overview

This project predicts a student's final grade (G3) using Machine Learning techniques. The model is trained on the Student Performance Dataset and uses various academic, demographic, and behavioral factors to estimate student performance.

## Dataset

* Dataset: Student Performance Dataset
* Source: UCI Machine Learning Repository
* Target Variable: G3 (Final Grade)

## Project Workflow

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Encoding
5. Train-Test Split
6. Model Training
7. Model Evaluation
8. Model Saving
9. Prediction using Saved Model

## Machine Learning Models Used

* Linear Regression
* Decision Tree Regressor
* Random Forest Regressor

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Joblib
* Jupyter Notebook

## Project Structure

Student-Performance-Prediction/

├── data/

├── models/

│   └── student_model.pkl

├── notebooks/

│   └── eda.ipynb

├── outputs/

├── src/

├── requirements.txt

├── README.md

└── main.py

## How to Run

1. Create Virtual Environment

python -m venv venv

2. Activate Virtual Environment

Windows CMD:

venv\Scripts\activate

PowerShell:

venv\Scripts\Activate.ps1

3. Install Dependencies

pip install -r requirements.txt

4. Run the Project

python main.py

## Features

* Data Cleaning
* Feature Encoding
* Model Training
* Performance Evaluation
* Model Persistence using Joblib
* Prediction on New Data

## Author

Manasvi Nayak
