from pydantic import BaseModel
from datetime import datetime

class CarFeatures(BaseModel):
    year: int
    mileage: int
    brand_id: int
    model_id: int

class PredictionResponse(BaseModel):
    predicted_price: float
    timestamp: datetime

class StatsResponse(BaseModel):
    total_predictions: int
    avg_price: float
    min_price: float
    max_price: float
