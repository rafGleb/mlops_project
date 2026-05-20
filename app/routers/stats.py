from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import PredictionHistory
from app.schemas import StatsResponse

router = APIRouter()

@router.get("/stats", response_model=StatsResponse)
def get_stats(db: Session = Depends(get_db)):
    total = db.query(PredictionHistory).count()
    avg_price = db.query(func.avg(PredictionHistory.predicted_price)).scalar() or 0
    min_price = db.query(func.min(PredictionHistory.predicted_price)).scalar() or 0
    max_price = db.query(func.max(PredictionHistory.predicted_price)).scalar() or 0
    
    return StatsResponse(
        total_predictions=total,
        avg_price=float(avg_price),
        min_price=float(min_price),
        max_price=float(max_price)
    )