from fastapi import APIRouter
from api.schemas.request import PriceRequest
from api.schemas.response import PriceResponse

# En producción, cargarías modelos (elasticidad, forecast, Q) desde /models/trained_models
# Aquí haremos una regla simple por demo.

router = APIRouter()

@router.post("/recommend", response_model=PriceResponse)
def recommend_price(req: PriceRequest):
    # Regla simple: baja precio si inventario alto y demanda baja; sube si al revés.
    base = req.current_price
    adj = 0.0
    if req.inventory_level > 30 and req.demand_forecast < 10:
        adj = -0.05 * base
    elif req.inventory_level < 10 and req.demand_forecast > 15:
        adj = 0.05 * base
    rec = round(base + adj, 2)
    return PriceResponse(recommended_price=rec, rationale="Regla heurística de demostración")
