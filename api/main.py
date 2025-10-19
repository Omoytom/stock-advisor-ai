from fastapi import FastAPI
from api.routes import predict, health

app = FastAPI(title="StockAdvisorAI API")

app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(predict.router, prefix="/predict", tags=["predict"])

@app.get("/")
def root():
    return {"app": "StockAdvisorAI", "status": "running"}