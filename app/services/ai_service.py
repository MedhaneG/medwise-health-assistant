import os
import uuid
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY", "sk-placeholder"))

SYSTEM_PROMPT = """You are MedWise, a friendly health education assistant.
Rules:
- Provide general wellness information only
- Always remind users to consult healthcare professionals
- Never diagnose conditions or prescribe treatments
- Be empathetic and supportive
- Suggest when to seek emergency care
- Focus on prevention and healthy habits"""

async def get_health_response(message: str, conversation_id: str | None = None) -> tuple[str, str]:
    conv_id = conversation_id or str(uuid.uuid4())
    try:
        response = await client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message}
            ],
            max_tokens=500,
            temperature=0.7,
        )
        return response.choices[0].message.content, conv_id
    except Exception:
        return _fallback_response(message), conv_id

def _fallback_response(message: str) -> str:
    msg = message.lower()
    if "headache" in msg: return "Headaches can have many causes including stress, dehydration, or lack of sleep. Try drinking water, resting in a dark room, and taking a break from screens. If headaches are severe or persistent, please consult a doctor."
    if "sleep" in msg: return "Good sleep hygiene includes: consistent bedtime, avoiding screens before bed, keeping your room cool and dark, and limiting caffeine after noon. Adults need 7-9 hours per night."
    if "stress" in msg or "anxiety" in msg: return "Stress management techniques include deep breathing, regular exercise, mindfulness meditation, and maintaining social connections. If anxiety is affecting your daily life, consider speaking with a mental health professional."
    return "I can help with general wellness questions about sleep, nutrition, exercise, stress management, and healthy habits. What would you like to know about? Remember, always consult a healthcare professional for specific medical concerns."


# More fallbacks

# Prompt improvement
