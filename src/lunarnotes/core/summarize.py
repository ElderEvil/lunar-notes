import requests
from src.lunarnotes.core.config import settings

OLLAMA_API_URL = "http://localhost:11434/api/generate"


def summarize(text: str) -> str:
    """
    Summarize text using LLM backend:
    - ollama (local REST API)
    - openai (remote API)
    - none (returns input text unchanged)
    """
    backend = settings.LLM_BACKEND.lower()

    if backend == "ollama":
        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": f"Summarize transcript:\n\n{text}",
            "stream": False,
        }
        r = requests.post(settings.OLLAMA_URL, json=payload, timeout=30)
        r.raise_for_status()
        return r.json().get("response", "").strip()

    if backend == "openai":
        from openai import OpenAI  # noqa: PLC0415

        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a meeting note assistant."},
                {"role": "user", "content": f"Summarize:\n\n{text}"},
            ],
            temperature=0.4,
        )
        return resp.choices[0].message.content.strip()

    if backend == "none":
        return text

    msg = f"Unsupported LLM_BACKEND: {backend}"
    raise ValueError(msg)
