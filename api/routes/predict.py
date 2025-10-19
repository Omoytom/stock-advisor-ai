
from fastapi import APIRouter, HTTPException
from api.schemas import PredictRequest, PredictResponse
from typing import List
import random

router = APIRouter()

@router.post("/", response_model=PredictResponse)
def predict(req: PredictRequest):
    # Placeholder inference - replace with real inference_service
    if not req.symbol:
        raise HTTPException(status_code=400, detail="symbol required")
    # fake response
    base = random.uniform(100, 500)
    preds = [round(base + i*random.uniform(-1, 3), 2) for i in range(5)]
    conf = round(random.uniform(0.6, 0.95), 2)
    trend = "Uptrend" if preds[-1] > preds[0] else "Downtrend"
    rec = "BUY" if trend == "Uptrend" and conf > 0.7 else ("SELL" if not trend=="Uptrend" and conf>0.7 else "HOLD")
    return PredictResponse(
        symbol=req.symbol,
        predicted_trend=trend,
        confidence=conf,
        recommendation=rec,
        next_5_day_prediction=preds
    )