from functools import lru_cache

from pyannote.audio import Pipeline

from .config import settings


@lru_cache(maxsize=1)
def get_pipeline():
    return Pipeline.from_pretrained(
        "pyannote/speaker-diarization",
        use_auth_token=settings.HF_TOKEN,
    )


def diarize(audio_file: str):
    pipeline = get_pipeline()
    return pipeline(audio_file)
