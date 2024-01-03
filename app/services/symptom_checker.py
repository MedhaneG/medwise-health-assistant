"""Basic symptom information provider (educational only)."""

SYMPTOM_INFO = {
    "headache": {"common_causes": ["Tension", "Dehydration", "Eye strain", "Stress", "Lack of sleep"], "when_to_see_doctor": "Severe sudden headache, headache with fever/stiff neck, or headaches that worsen over time", "self_care": ["Rest in dark quiet room", "Stay hydrated", "OTC pain relief if appropriate", "Apply cold compress"]},
    "fatigue": {"common_causes": ["Poor sleep", "Stress", "Dehydration", "Poor nutrition", "Sedentary lifestyle"], "when_to_see_doctor": "Fatigue lasting more than 2 weeks, or accompanied by unexplained weight loss", "self_care": ["Improve sleep hygiene", "Exercise regularly", "Eat balanced meals", "Manage stress"]},
    "sore_throat": {"common_causes": ["Viral infection", "Dry air", "Allergies", "Voice strain"], "when_to_see_doctor": "Severe pain, difficulty swallowing, fever above 101F, or lasting more than a week", "self_care": ["Warm liquids", "Salt water gargle", "Rest voice", "Stay hydrated"]},
}

def get_symptom_info(symptom: str) -> dict:
    key = symptom.lower().replace(" ", "_")
    if key in SYMPTOM_INFO:
        return {"symptom": symptom, **SYMPTOM_INFO[key], "disclaimer": "This is educational information only. Please consult a healthcare professional."}
    return {"symptom": symptom, "message": "I don't have specific information about this symptom. Please consult a healthcare professional.", "disclaimer": "Always seek professional medical advice for health concerns."}
