import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_predict():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/api/v1/predict", json={
            "year": 2015,
            "mileage": 80000,
            "brand_id": 0,
            "model_id": 572
        })
    assert response.status_code == 200
    assert "predicted_price" in response.json()
    assert isinstance(response.json()["predicted_price"], (int, float))
    assert response.json()["predicted_price"] > 0

@pytest.mark.asyncio
async def test_predict_invalid_data():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/api/v1/predict", json={
            "year": "not_a_number",  # неверный тип
            "mileage": 80000,
            "brand_id": 0,
            "model_id": 572
        })
    assert response.status_code == 422  # Validation error

@pytest.mark.asyncio
async def test_stats():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/v1/stats")
    assert response.status_code == 200
    assert "total_predictions" in response.json()
    assert "avg_price" in response.json()
    assert "min_price" in response.json()
    assert "max_price" in response.json()
    assert isinstance(response.json()["total_predictions"], int)

@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

@pytest.mark.asyncio
async def test_root():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 200
    assert "message" in response.json()