from fastapi import APIRouter
from pydantic import BaseModel

from app.services.conversation_services import get_response

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

class ChatRequest(BaseModel):
    message: str

@router.post("/")
def chat(request: ChatRequest):
    response = get_response(request.message)

    return {
        "user_message": request.message,
        "response": response
}