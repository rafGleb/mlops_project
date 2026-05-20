from fastapi import FastAPI
from app.database import engine, Base
from app.routers import predict, stats
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Создание таблиц в БД
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Car Price Prediction API")

app.include_router(predict.router, prefix="/api/v1", tags=["prediction"])
app.include_router(stats.router, prefix="/api/v1", tags=["statistics"])

@app.get("/")
def root():
    return {"message": "Car Price Prediction API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}