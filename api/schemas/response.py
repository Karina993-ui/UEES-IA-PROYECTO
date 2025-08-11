from pydantic import BaseModel

class PriceResponse(BaseModel):
    recommended_price: float
    rationale: str
