import os
from pydoc import text
import tempfile
from faster_whisper import WhisperModel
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
#Load Whisper model
model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)
# Transcribe audio to text

@router.post("/transcribe")

async def transcribe_voice(file: UploadFile = File(...)):

    if not file.content_type or not file.content_type.startswith("audio/"):

        raise HTTPException(

            status_code=400,

            detail="Please upload a valid audio file."

        )

    suffix = os.path.splitext(file.filename or "")[1] or ".wav"

    temp_path = None

    try:

        with tempfile.NamedTemporaryFile(

            delete=False,

            suffix=suffix

        ) as temp_file:

            temp_file.write(await file.read())

            temp_path = temp_file.name

        segments, info = model.transcribe(temp_file.name, language="ar")

        transcript = " ".join(

            segment.text.strip() for segment in segments

        )

        return {

            "status": "success",

            "language": info.language,

            "transcript": transcript

        }

    finally:

        if temp_path and os.path.exists(temp_path):

            os.remove(temp_path)