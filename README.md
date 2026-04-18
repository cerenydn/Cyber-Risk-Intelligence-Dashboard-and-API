# Cyber Risk Intelligence Dashboard & Severity Prediction API

This project combines cyber attack data analysis, interactive dashboarding and machine learning deployment.

## Project Overview
- Analyzed cyber attack patterns across industries
- Built an interactive Power BI dashboard
- Created a machine learning model to predict cyber attack severity
- Deployed the final model with FastAPI

## Models Tested
- Random Forest
- Gradient Boosting
- XGBoost
- CatBoost

Gradient Boosting was selected as the final model because it achieved the best overall performance with 75% accuracy.

## Features Used
- Attack Type
- Industry
- Risk Score
- Response Time
- Compromised Data Size

The original dataset was based on a synthetic cybersecurity dataset from Kaggle. A cleaned and transformed version used in this project is included as cyber_risk_final.csv.

## Dashboard Preview
![Dashboard](dashboard.png)
![Dashboard](dashboard2.png)

## API Preview
![Swagger](swagger.png)

## Model Performance
![Accuracy](accuracy.png)

## Running the API

```bash
uvicorn app:app --reload

Then open:
http://127.0.0.1:8000/docs
