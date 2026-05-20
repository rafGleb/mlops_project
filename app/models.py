from sqlalchemy import Column, Integer, Float, DateTime
from datetime import datetime
from app.database import Base

class PredictionHistory(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    year = Column(Integer)
    mileage = Column(Float)
    brand_id = Column(Integer)
    model_id = Column(Integer)
    predicted_price = Column(Float)
