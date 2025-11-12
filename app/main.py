from fastapi import FastAPI
from app.routers import materials

app = FastAPI(
    title="API IOT",
    version="1.0.0",
    description="API com dados reais entregando em fromato JSON para"
)

app.include_router(materials.router, prefix="/v1/materials", tags=["materials"])

@app.get("/v1/health")
def health():
    return {"status": "ok"}
