import pandas as pd
import joblib


def load_dataset():

    return pd.read_csv(
        "data/clean_supply_chain.csv"
    )


def load_model():

    return joblib.load(
        "models/risk_model.pkl"
    )