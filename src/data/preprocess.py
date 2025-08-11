import argparse
import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler, MinMaxScaler
from src.utils.io import write_any

def build_dataset(df: pd.DataFrame) -> pd.DataFrame:
    # Limpieza básica
    if "Ram" in df.columns and df["Ram"].dtype == object:
        df["Ram"] = df["Ram"].str.replace("GB", "", regex=False).astype(int)
    if "Weight" in df.columns and df["Weight"].dtype == object:
        df["Weight"] = df["Weight"].str.replace("kg", "", regex=False).astype(float)

    # Crear/sanar demanda si no existe
    if "Demanda" not in df.columns:
        np.random.seed(42)
        base = 1000 - df["Price_euros"] * 0.7 + df["Ram"] * 5
        ruido = np.random.normal(0, 30, size=len(df))
        df["Demanda"] = np.clip(base + ruido, 0, None)

    # Features mínimas
    features = ["Company", "TypeName", "Ram", "Weight", "Price_euros"]
    df = df.dropna(subset=features + ["Demanda"])

    # One-hot + escala
    X_raw = df[features].copy()
    categorical_cols = ["Company", "TypeName"]
    numerical_cols = ["Ram", "Weight", "Price_euros"]

    encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
    X_cat = encoder.fit_transform(X_raw[categorical_cols])

    scaler = StandardScaler()
    X_num = scaler.fit_transform(X_raw[numerical_cols])

    X = np.hstack([X_cat, X_num])
    y = df["Demanda"].values.reshape(-1, 1)

    scaler_y = MinMaxScaler()
    y_scaled = scaler_y.fit_transform(y)

    # Guardar matrices como columnas para downstream simple
    X_df = pd.DataFrame(X)
    X_df.columns = [f"x{i}" for i in range(X_df.shape[1])]
    out = pd.concat([X_df, pd.DataFrame({"Demanda_scaled": y_scaled.ravel(), "Demanda": y.ravel()})], axis=1)

    # Metadatos simples
    out.attrs["categorical_cols"] = categorical_cols
    out.attrs["numerical_cols"] = numerical_cols
    return out

def main(args=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Ruta CSV raw (laptop_price.csv)")
    parser.add_argument("--output", required=True, help="Ruta de salida (parquet/csv)")
    a = parser.parse_args(args)

    df = pd.read_csv(a.input)
    dataset = build_dataset(df)
    write_any(dataset, a.output)
    print(f"Dataset procesado -> {a.output} | filas={len(dataset)} cols={dataset.shape[1]}")

if __name__ == "__main__":
    main()
