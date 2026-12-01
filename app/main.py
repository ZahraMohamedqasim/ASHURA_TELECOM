from app.api.chat import router as chat_router
from fastapi import FastAPI
from app.api.support import router as support_router
# Create the FastAPI application
app = FastAPI(
    title="Ashura Telecom API",
    description="AI Powered Customer Support System",
    version="1.0.0"
)
app.include_router(chat_router)
app.include_router(support_router)

#Home endpoint
@app.get("/")
def home():
    return {
        "company": "Ashura Telecom",
        "message": "Welcome to Ashura Telecom AI Call Center",
        "status": "Backend is running"
    }
#Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "Ashura Telecom Backend"
    }