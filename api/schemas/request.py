from pydantic import BaseModel

class PriceRequest(BaseModel):
    sku: str
    current_price: float
    demand_forecast: float
    competitor_price: float | None = None
    inventory_level: int
