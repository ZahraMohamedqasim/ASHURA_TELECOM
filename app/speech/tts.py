import edge_tts

async def generate_audio(text: str, output_path: str) -> None:
    voice = "ar-IQ-RanaNeural"

    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_path)