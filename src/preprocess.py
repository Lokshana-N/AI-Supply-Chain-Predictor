import pandas as pd
import os


DATA_PATH = "data/supply_chain.csv"


def load_data():
    return pd.read_csv(
    DATA_PATH,
    sep="\t"
)


def clean_data(df):

    df = df.drop_duplicates()

    df = df.fillna(method="ffill")

    return df


def engineer_features(df):

    if "Defect rates" in df.columns:
        df["High_Defect"] = (
            df["Defect rates"]
            > df["Defect rates"].median()
        ).astype(int)

    if "Stock levels" in df.columns:
        df["Low_Stock"] = (
            df["Stock levels"]
            < df["Stock levels"].median()
        ).astype(int)

    if "Order quantities" in df.columns:
        df["High_Order"] = (
            df["Order quantities"]
            > df["Order quantities"].median()
        ).astype(int)

    return df


def save_clean(df):

    os.makedirs("data", exist_ok=True)

    df.to_csv(
        "data/clean_supply_chain.csv",
        index=False
    )


if __name__ == "__main__":

    print("Loading dataset...")

    df = load_data()

    print("Cleaning dataset...")

    df = clean_data(df)

    print("Engineering features...")

    df = engineer_features(df)

    save_clean(df)

    print("Clean dataset saved.")