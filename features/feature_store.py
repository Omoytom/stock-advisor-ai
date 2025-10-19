
# Minimal feature store example (file-based)
import os
import pandas as pd

DATA_DIR = os.environ.get("DATA_DIR", "data/")

def save_features(symbol: str, df: pd.DataFrame):
    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, f"{symbol}_features.csv")
    df.to_csv(path, index=False)
    return path

def load_features(symbol: str) -> pd.DataFrame:
    path = os.path.join(DATA_DIR, f"{symbol}_features.csv")
    return pd.read_csv(path)

