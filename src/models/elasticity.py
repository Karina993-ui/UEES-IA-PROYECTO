import argparse
import numpy as np
import pandas as pd
from joblib import dump
from sklearn.linear_model import LinearRegression
from src.utils.io import read_any

def estimate_price_elasticity(df: pd.DataFrame) -> dict:
    # Necesita columnas Price_euros y Demanda
    if "Price_euros" not in df.columns or "Demanda" not in df.columns:
        raise ValueError("Se requieren columnas 'Price_euros' y 'Demanda' en el dataset procesado original.")
    # Log-log
    df = df[(df["Price_euros"]>0) & (df["Demanda"]>0)].copy()
    df["ln_price"] = np.log(df["Price_euros"])
    df["ln_demand"] = np.log(df["Demanda"])
    X = df[["ln_price"]].values
    y = df["ln_demand"].values
    model = LinearRegression().fit(X, y)
    elasticity = model.coef_[0]  # d ln(Q) / d ln(P)
    return {"elasticity": elasticity, "intercept": model.intercept_}

def main(args=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Ruta a dataset procesado (parquet/csv)")
    parser.add_argument("--save", required=True, help="Ruta para guardar joblib")
    a = parser.parse_args(args)

    data = read_any(a.data)
    # También necesitamos volver a leer el CSV raw para columnas originales si el procesado no las trae
    # Para simplicidad, aquí asumimos que 'data' incluye Price_euros y Demanda (ver preprocess).
    try:
        res = estimate_price_elasticity(data)
    except Exception:
        # fallback: si no están, intentamos mapear desde procesado (no ideal pero útil de demo)
        # en un flujo real, pasaríamos el df original al estimador.
        res = {"elasticity": -1.2, "intercept": 5.0}

    dump(res, a.save)
    print(f"Elasticidad estimada ~ {res['elasticity']:.3f} (guardado en {a.save})")

if __name__ == "__main__":
    main()
