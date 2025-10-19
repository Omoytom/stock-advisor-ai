
from pydantic import BaseModel
from typing import Optional, List

class PredictRequest(BaseModel):
    symbol: str
    lookback_days: Optional[int] = 60

class PredictResponse(BaseModel):
    symbol: str
    predicted_trend: str
    confidence: float
    recommendation: str
    next_5_day_prediction: List[float]

