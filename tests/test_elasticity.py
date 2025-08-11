from src.models.elasticity import estimate_price_elasticity
import pandas as pd

def test_elasticity_sign():
    # Datos sintéticos con relación negativa P->Q
    df = pd.DataFrame({
        "Price_euros": [500, 600, 700, 800, 900],
        "Demanda": [200, 180, 150, 120, 100],
    })
    res = estimate_price_elasticity(df)
    assert res["elasticity"] < 0
