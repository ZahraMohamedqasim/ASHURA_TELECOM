from fastapi import APIRouter
from httpcore2 import request
from pydantic import BaseModel

#Create support router
router = APIRouter(
    prefix="/support",  
    tags=["Technical Support"]
)

#Define support request structure
class SupportRequest(BaseModel):
    customer_name: str
    issue_type: str
    description: str
#Create support ticket endpoint
@router.post("/ticket")
def create_ticket(request: SupportRequest):
    return {
        "status": "received",
        "message": "Your support request has been received.",
        "customer_name": request.customer_name,
        "issue_type": request.issue_type,
        "description": request.description
}