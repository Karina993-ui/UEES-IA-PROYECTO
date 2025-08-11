# Proyecto 6 — Sistema de Optimización de Precios Dinámicos (Retail 500+ tiendas)

**Objetivo:** Optimizar precios en tiempo real maximizando margen y volumen, considerando elasticidad de demanda, precios de competidores, inventario, estacionalidad y factores externos (clima/eventos).

## Componentes
- **Forecast de Demanda:** Prophet + LSTM (serie temporal por SKU/tienda).
- **Elasticidad Precio:** Modelo econométrico (log-log) y elasticidad por segmentos.
- **Optimización (RL):** Q-Learning tabular (baseline) con simulador de demanda-inventario-precio.
- **Scraper Competencia:** Esqueleto para scraping + parser.
- **API (FastAPI):** Endpoint para recomendar precio óptimo y simular escenarios.
- **Dashboard (Streamlit):** Control de KPIs y simulación what-if.
- **Simulador:** Ambiente sencillo para evaluar políticas de precios.

> **Nota:** Reemplace `data/raw/laptop_price_sample.csv` por su `laptop_price.csv`. Si su CSV ya tiene columna `Demanda`, el pipeline la usa; si no, se sintetiza una (regla simple) para poder entrenar.

## Estructura
```
proyecto-ia-[nombre]/
├── README.md
├── requirements.txt
├── setup.py
├── data/
│   ├── raw/                # ponga aquí 'laptop_price.csv'
│   ├── processed/
│   └── external/
├── src/
│   ├── __init__.py
│   ├── data/
│   ├── models/
│   ├── features/
│   ├── visualization/
│   └── utils/
├── models/
│   ├── trained_models/
│   └── model_configs/
├── notebooks/
│   ├── exploratory/
│   ├── modeling/
│   └── evaluation/
├── api/
│   ├── app.py
│   ├── routes/
│   └── schemas/
├── dashboard/
├── tests/
├── docs/
└── docker/
```

## Rápido inicio (local)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# Preprocesa datos
python -m src.data.preprocess --input data/raw/laptop_price.csv --output data/processed/dataset.parquet
# (o use el sample) 
python -m src.data.preprocess --input data/raw/laptop_price_sample.csv --output data/processed/dataset.parquet
# Entrena piezas clave
python -m src.models.elasticity --data data/processed/dataset.parquet --save models/trained_models/elasticity.joblib
python -m src.models.demand_forecasting --data data/processed/dataset.parquet --outdir models/trained_models
# Corre API
uvicorn api.app:app --reload
# Dashboard
streamlit run dashboard/streamlit_app.py
```

## Integración con su código de Colab
- Pegue su pipeline actual en `src/data/preprocess.py` (ya está incluido un esqueleto muy similar a lo que usó en Colab).
- Guarde artefactos (modelos) bajo `models/trained_models/` y cárguelos desde API/Dashboard.
- Los notebooks de experimentos vayan en `notebooks/*` (guías vacías incluidas).

## Roadmap sugerido
1) **MVP**: preprocesar, calcular elasticidad, forecast simple (Prophet), RL tabular + simulación offline.  
2) **Nivel 2**: LSTM + features exógenas (clima/eventos), scraping real, multi-agente por categoría.  
3) **Producción**: monitoreo de drift, test A/B por tienda, política con restricciones (precios mínimos/máximos, canastas).

## Licencia
MIT
