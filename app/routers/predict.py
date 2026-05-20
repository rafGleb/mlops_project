from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import CarFeatures, PredictionResponse
from app.models import PredictionHistory
from app.database import get_db
from app.ml_model import model_instance
from datetime import datetime

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
async def predict_price(car: CarFeatures, db: Session = Depends(get_db)):
    try:
        # Предсказание цены
        prediction = model_instance.predict(car.model_dump())
        
        # Сохранение в БД (только с существующими полями)
        db_record = PredictionHistory(
            year=car.year,
            mileage=car.mileage,
            brand_id=car.brand_id,
            model_id=car.model_id,
            predicted_price=prediction
        )
        db.add(db_record)
        db.commit()
        
        return PredictionResponse(
            predicted_price=prediction,
            timestamp=datetime.utcnow()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
