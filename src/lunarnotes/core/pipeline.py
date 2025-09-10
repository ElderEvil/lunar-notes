from .audio import to_wav
from .diarize import diarize
from .summarize import ollama_summarize
from .transcribe import transcribe_local


def process_obs_call(file: str, *, do_diarize: bool = False, do_summary: bool = False) -> dict:
    wav_file = to_wav(file)  # mkv → wav
    transcript = transcribe_local(wav_file, device="cuda")
    diarization = diarize(wav_file) if do_diarize else None
    summary = ollama_summarize(transcript["text"]) if do_summary else None

    return {
        "transcript": transcript,
        "diarization": diarization,
        "summary": summary,
    }
