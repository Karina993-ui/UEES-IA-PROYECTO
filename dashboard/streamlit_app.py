import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

st.set_page_config(page_title="Precios Dinámicos", layout="wide")
st.title("Dashboard — Sistema de Optimización de Precios")

col1, col2, col3 = st.columns(3)
price = col1.number_input("Precio actual (€)", value=899.0, step=10.0)
inv = col2.number_input("Inventario", value=20, step=1)
forecast = col3.number_input("Demanda pronosticada", value=12.0, step=1.0)

st.subheader("Recomendación rápida (heurística de demo)")
adj = 0.0
if inv > 30 and forecast < 10:
    adj = -0.05 * price
elif inv < 10 and forecast > 15:
    adj = 0.05 * price
rec = round(price + adj, 2)
st.metric("Precio recomendado", f"€ {rec}", delta=f"€ {round(adj,2)}")

st.caption("Integre aquí elasticidad, forecast y política RL para recomendaciones productivas.")
