import tempfile
from typing import Annotated

from fastapi import FastAPI, File, UploadFile
from src.lunarnotes.core import audio, summarize, transcribe
from src.lunarnotes.enums import Channels, NormalizeMode

app = FastAPI(title="LunaNotes API")


@app.post("/convert")
async def convert_api(
    file: Annotated[UploadFile, File()] = ...,
    ar: int = 16000,
    ac: Channels = Channels.MONO,
    mode: NormalizeMode | None = None,
):
    """
    Convert/normalize audio file.
    """
    with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as tmp:
        tmp.write(await file.read())
        tmp.flush()
        wav = audio.to_wav(tmp.name, ar=ar, ac=ac)
    if mode:
        wav = audio.normalize_audio(wav, mode)
    return {"output": wav}


@app.post("/transcribe")
async def transcribe_api(file: Annotated[UploadFile, File()] = ..., summarize_output: bool = False):  # noqa: FBT001, FBT002
    """
    Transcribe audio using configured backend (local or OpenAI).
    """
    with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as tmp:
        tmp.write(await file.read())
        tmp.flush()
        wav = audio.to_wav(tmp.name)

    result = transcribe.transcribe(wav)
    output = {"text": result["text"]}

    if summarize_output:
        output["summary"] = summarize.summarize(result["text"])
    return output


@app.post("/summarize")
async def summarize_api(payload: dict):
    """
    Summarize text using configured backend (Ollama or OpenAI).
    """
    text = payload.get("text", "")
    summary_text = summarize.summarize(text)
    return {"summary": summary_text}
