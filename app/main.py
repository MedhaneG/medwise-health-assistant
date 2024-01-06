from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import chat, health_tools, history

app = FastAPI(title="MedWise Health Assistant", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(health_tools.router, prefix="/api/tools", tags=["tools"])
app.include_router(history.router, prefix="/api/history", tags=["history"])

@app.get("/health")
async def health(): return {"status": "ok", "service": "medwise"}


# CORS fix
