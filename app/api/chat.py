from fastapi import APIRouter
from pydantic import BaseModel

#Create chat router
router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

#Define message structure
class ChatRequest(BaseModel):
        message: str
#Chat endpoint
@router.post("/")
def chat(request: ChatRequest):
    return {
        "user_message": request.message,
        "response": "Welcome to Ashura Telecom! How can I help you?"
}