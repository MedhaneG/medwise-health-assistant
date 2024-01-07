import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_bmi_normal():
    async with AsyncClient(app=app, base_url="http://test") as client:
        res = await client.post("/api/tools/bmi", json={"weight_kg": 70, "height_cm": 175})
        assert res.status_code == 200
        data = res.json()
        assert data["category"] == "Normal"
        assert 20 < data["bmi"] < 25

@pytest.mark.asyncio
async def test_water_intake():
    async with AsyncClient(app=app, base_url="http://test") as client:
        res = await client.post("/api/tools/water-intake", json={"weight_kg": 70, "activity_level": "moderate"})
        assert res.status_code == 200
        assert res.json()["recommended_liters"] > 0

@pytest.mark.asyncio
async def test_wellness_tips():
    async with AsyncClient(app=app, base_url="http://test") as client:
        res = await client.get("/api/tools/wellness-tips")
        assert res.status_code == 200
        assert len(res.json()["tips"]) > 0

