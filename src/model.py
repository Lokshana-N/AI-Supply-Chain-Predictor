import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

print("Loading dataset...")

df = pd.read_csv("data/clean_supply_chain.csv")

target = "risk_classification"

# Remove high-cardinality columns
drop_cols = [
    "product_id",
    "supplier_id"
]

X = df.drop(columns=[target] + drop_cols)

y = df[target]

# Only encode supplier_country
X = pd.get_dummies(X, columns=["supplier_country"])

print("Features:", X.shape[1])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training model...")

model = RandomForestClassifier(
    n_estimators=50,   # reduced from 100
    max_depth=15,      # speed optimization
    random_state=42,
    n_jobs=-1          # use all CPU cores
)

model.fit(X_train, y_train)

preds = model.predict(X_test)

acc = accuracy_score(y_test, preds)

print(f"Accuracy: {acc:.4f}")

joblib.dump(model, "models/risk_model.pkl")
joblib.dump(list(X.columns), "models/features.pkl")

print("Model saved successfully.")