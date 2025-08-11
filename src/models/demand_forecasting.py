import argparse
import pandas as pd
from pathlib import Path
from joblib import dump
from src.utils.io import read_any

def prophet_stub(outdir: Path):
    # Esqueleto: en producción crearías una serie por SKU y entrenarías Prophet
    # Aquí guardamos un dict simple para la demo
    model = {"type": "prophet_stub", "note": "Integre Prophet aquí"}
    dump(model, outdir / "prophet_stub.joblib")

def lstm_stub(outdir: Path):
    model = {"type": "lstm_stub", "note": "Integre Keras LSTM aquí"}
    dump(model, outdir / "lstm_stub.joblib")

def main(args=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Ruta dataset procesado")
    parser.add_argument("--outdir", required=True, help="Directorio de salida de modelos")
    a = parser.parse_args(args)

    df = read_any(a.data)
    outdir = Path(a.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    prophet_stub(outdir)
    lstm_stub(outdir)
    print(f"Guardados stubs de forecast en {outdir}")

if __name__ == "__main__":
    main()
