# MedWise Health Assistant

AI-powered health assistant chatbot that provides basic health guidance and educational wellness support.

## Tech Stack
- Python (FastAPI backend)
- OpenAI API integration
- React frontend (chat UI)
- SQLite for conversation history

## Features
- Symptom checker (educational only)
- Wellness tips and advice
- BMI calculator
- Water intake tracker
- Medication reminders
- Conversational AI interface

## Disclaimer
This is an educational tool and NOT a substitute for professional medical advice.

## Setup
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Endpoints
- POST /api/chat/ - Send message
- POST /api/tools/bmi - Calculate BMI
- POST /api/tools/water-intake - Water recommendation
- GET /api/tools/wellness-tips - Get tips

