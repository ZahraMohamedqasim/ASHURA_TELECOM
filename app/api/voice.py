from fastapi import APIRouter, UploadFile, File, HTTPException
#Create voice router
router = APIRouter(
prefix="/voice",
tags=["Voice"]
)
#Voice input endpoint
@router.post("/upload")
async def upload_voice(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("audio/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid audio file."
    )

    return {
        "status": "received",
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "Audio file uploaded successfully."
}