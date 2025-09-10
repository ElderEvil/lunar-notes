from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Centralized config for LunaNotes."""

    # Paths
    BASE_DIR: Path = Path(__file__).resolve().parent.parent
    INPUT_DIR: Path = BASE_DIR / "input"
    OUTPUT_DIR: Path = BASE_DIR / "output"

    # Path to ffmpeg binary
    FFMPEG_BIN: str = "ffmpeg"

    # Backend selection
    WHISPER_BACKEND: str = "local"  # "local" | "openai"
    LLM_BACKEND: str = "ollama"  # "ollama" | "openai" | "none"

    # Whisper config
    WHISPER_MODEL: str = "base"
    WHISPER_DEVICE: str = "cuda"

    # Ollama config
    OLLAMA_URL: str = "http://localhost:11434/api/generate"
    OLLAMA_MODEL: str = "llama3"

    # OpenAI config
    OPENAI_API_KEY: str | None = None

    # HuggingFace token (optional)
    HF_TOKEN: str | None = None

    class Config:
        env_file = Path(__file__).resolve().parent.parent / ".env"


settings = Settings()

# Ensure input/output dirs exist
settings.INPUT_DIR.mkdir(exist_ok=True)
settings.OUTPUT_DIR.mkdir(exist_ok=True)
