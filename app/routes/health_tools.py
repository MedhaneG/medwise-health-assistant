from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class BMIRequest(BaseModel):
    weight_kg: float
    height_cm: float

class BMIResponse(BaseModel):
    bmi: float
    category: str
    recommendation: str

@router.post("/bmi", response_model=BMIResponse)
async def calculate_bmi(data: BMIRequest):
    height_m = data.height_cm / 100
    bmi = round(data.weight_kg / (height_m ** 2), 1)
    if bmi < 18.5: cat, rec = "Underweight", "Consider consulting a nutritionist for a healthy weight gain plan."
    elif bmi < 25: cat, rec = "Normal", "Great! Maintain your healthy lifestyle with balanced nutrition and regular exercise."
    elif bmi < 30: cat, rec = "Overweight", "Consider increasing physical activity and reviewing your diet with a healthcare provider."
    else: cat, rec = "Obese", "Please consult a healthcare professional for personalized guidance."
    return BMIResponse(bmi=bmi, category=cat, recommendation=rec)

class WaterRequest(BaseModel):
    weight_kg: float
    activity_level: str = "moderate"  # low, moderate, high

@router.post("/water-intake")
async def water_intake(data: WaterRequest):
    base = data.weight_kg * 0.033
    multiplier = {"low": 0.9, "moderate": 1.0, "high": 1.2}.get(data.activity_level, 1.0)
    liters = round(base * multiplier, 1)
    return {"recommended_liters": liters, "glasses": round(liters / 0.25), "tip": "Spread intake throughout the day. Drink more in hot weather or during exercise."}

@router.get("/wellness-tips")
async def wellness_tips():
    return {"tips": [
        "Aim for 7-9 hours of sleep each night",
        "Stay hydrated - drink water before you feel thirsty",
        "Take a 5-minute walk every hour if you sit at a desk",
        "Practice deep breathing for 5 minutes daily",
        "Eat at least 5 servings of fruits and vegetables daily",
        "Limit screen time 1 hour before bed",
        "Connect with friends or family regularly",
        "Take breaks and practice mindfulness",
    ]}


# Edge case fix

# Rotation
