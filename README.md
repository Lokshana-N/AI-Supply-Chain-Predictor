# AI Supply Chain Risk Predictor

## Overview
AI-powered Supply Chain Analytics Dashboard built using Machine Learning and Streamlit.

## Dataset
- 113,097 Records
- 18 Features
- Risk Classification:
  - High Risk
  - Moderate Risk
  - Low Risk

## Technologies
- Python
- Streamlit
- Pandas
- Scikit-Learn
- Plotly

## Features
- Executive Dashboard
- Inventory Intelligence
- Supplier Intelligence
- Logistics Intelligence
- Risk Prediction
- AI Recommendations

## Model Performance

Accuracy: 100%

## Run

```bash
python src/preprocess.py
python src/model.py
streamlit run src/dashboard.py
## Train Model

python src/model.py

This generates:

- models/risk_model.pkl
- models/features.pkl