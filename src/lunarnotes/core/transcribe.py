import whisper

from .config import settings


def transcribe(audio_file: str, model_size: str | None = None, device: str | None = None) -> dict:
    """
    Transcribe audio depending on configured backend.
    - local: openai-whisper (GPU/CPU)
    - openai: Whisper API endpoint
    """
    backend = settings.WHISPER_BACKEND.lower()

    if backend == "local":
        model = whisper.load_model(model_size or settings.WHISPER_MODEL, device=device or settings.WHISPER_DEVICE)
        return model.transcribe(audio_file, verbose=False)

    if backend == "openai":
        from openai import OpenAI  # noqa: PLC0415

        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        with open(audio_file, "rb") as f:
            transcript = client.audio.transcriptions.create(model="whisper-1", file=f)
        return {"text": transcript.text}

    msg = f"Unsupported WHISPER_BACKEND: {backend}"
    raise ValueError(msg)
