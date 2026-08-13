import joblib
import pandas as pd
from pathlib import Path


# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "lasso_reliance_model.pkl"
FEATURE_PATH = BASE_DIR / "models" / "feature_names.pkl"


# Load model and feature names
model = joblib.load(MODEL_PATH)
feature_names = joblib.load(FEATURE_PATH)


def predict(data: dict):

    df = pd.DataFrame([data])

    # Ensure exactly the same feature order
    # used during model training
    df = df[feature_names]

    prediction = model.predict(df)[0]

    return float(prediction)