from fastapi import FastAPI
from api.routes import pricing
app = FastAPI(title="API Precios Dinámicos", version="0.1.0")
app.include_router(pricing.router, prefix="/pricing", tags=["pricing"])

@app.get("/health")
def health():
    return {"status": "ok"}
