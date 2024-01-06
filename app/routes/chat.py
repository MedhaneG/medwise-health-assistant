from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.ai_service import get_health_response

router = APIRouter()

class ChatMessage(BaseModel):
    message: str
    conversation_id: str | None = None

class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    disclaimer: str = "This is educational information only. Consult a healthcare professional for medical advice."

@router.post("/", response_model=ChatResponse)
async def chat(msg: ChatMessage):
    try:
        response, conv_id = await get_health_response(msg.message, msg.conversation_id)
        return ChatResponse(response=response, conversation_id=conv_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Disclaimer

# Validation
