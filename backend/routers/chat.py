
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.services.gemini_service import generate_music_response

router = APIRouter(prefix="/ai", tags=["AI Assistant"])


class ChatMessage(BaseModel):
    role: str
    text: str


class ChatRequest(BaseModel):
    message: str
    history: list[ChatMessage] = Field(default_factory=list)


@router.post("/chat")
def chat_with_soundly(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:
        history = [
            message.model_dump()
            for message in request.history
            if message.role in ["user", "assistant"]
        ]

        answer = generate_music_response(
            request.message,
            history
        )

        return {
            "user_message": request.message,
            "ai_response": answer
        }

    except Exception:
        import logging
        logging.exception("Soundly AI chat failed")

        raise HTTPException(
            status_code=500,
            detail="AI assistant is temporarily unavailable."
        )
