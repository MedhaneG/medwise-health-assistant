from fastapi import APIRouter
from app.database import get_conversations, save_message
from pydantic import BaseModel

router = APIRouter()

@router.get("/{conversation_id}")
async def get_history(conversation_id: str):
    messages = get_conversations(conversation_id)
    return {"conversation_id": conversation_id, "messages": messages}

@router.delete("/{conversation_id}")
async def delete_history(conversation_id: str):
    return {"deleted": True}

