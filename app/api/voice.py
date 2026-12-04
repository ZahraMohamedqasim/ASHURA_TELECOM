import os
from pydoc import text
import tempfile
from urllib import response
from faster_whisper import WhisperModel
from fastapi import APIRouter, UploadFile, File, HTTPException
from httpcore2 import request
from app.services.conversation_services import get_response
from fastapi.responses import FileResponse
from pathlib import Path
from pydantic import BaseModel

from app.speech.tts import generate_audio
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
MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "faster-whisper-small"
model = WhisperModel(str(MODEL_PATH), device="cpu", compute_type="int8", local_files_only=True)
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
        response = get_response(transcript)
        return {

            "status": "success",

            "language": info.language,

            "transcript": transcript,
            "response": response
        }

    finally:

        if temp_path and os.path.exists(temp_path):

            os.remove(temp_path)
class TTSRequest(BaseModel):
    text: str

@router.post("/speak")
async def speak(request: TTSRequest):
    output_path = "app/speech/reply.mp3"

    await generate_audio(request.text, output_path)

    return FileResponse(
        output_path,
        media_type="audio/mpeg",
        filename="reply.mp3"
    )    
@router.post("/ask")
async def ask_by_voice(file: UploadFile = File(...)):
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

        segments, info = model.transcribe(temp_path, language="ar")
        transcript = " ".join(
            segment.text.strip() for segment in segments
        )

        answer = get_response(transcript)

        output_path = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                "..",
                "speech",
                "reply.mp3"
            )
        )

        await generate_audio(answer, output_path)

        return FileResponse(
        output_path,
        media_type="audio/mpeg",
        filename="reply.mp3"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)