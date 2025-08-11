import os
import pandas as pd

def ensure_dir(path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)

def read_any(path: str) -> pd.DataFrame:
    if path.endswith(".csv"):
        return pd.read_csv(path)
    if path.endswith(".parquet"):
        return pd.read_parquet(path)
    raise ValueError(f"Formato no soportado: {path}")

def write_any(df: pd.DataFrame, path: str):
    ensure_dir(path)
    if path.endswith(".csv"):
        df.to_csv(path, index=False)
    elif path.endswith(".parquet"):
        df.to_parquet(path, index=False)
    else:
        raise ValueError(f"Formato no soportado: {path}")
