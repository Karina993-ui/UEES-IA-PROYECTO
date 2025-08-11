# Arquitectura Técnica (resumen)
- **Data Layer**: `src/data/preprocess.py` prepara dataset unificado.
- **Features**: `src/features/` (reservado para futuras transformaciones).
- **Models**: 
  - Elasticidad (`src/models/elasticity.py`)
  - Pronóstico (`src/models/demand_forecasting.py`)
  - RL de precios (`src/models/pricing_rl.py`)
- **Sirviendo**: `api/` (FastAPI), `dashboard/` (Streamlit).
- **Modelos**: guardados en `models/trained_models/`.
