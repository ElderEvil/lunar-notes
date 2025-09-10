# 🌙📝 LunaNotes

**LunaNotes** is a lightweight, **FFmpeg‑first toolkit** for working with recordings simply and fast.  
It provides a **CLI interface** by default, with an **optional web API** for integration.  

At its core, LunaNotes wraps **FFmpeg** for robust media processing. Optional extensions allow you to:
- 🎙 transcribe speech with Whisper/Faster‑Whisper (local or OpenAI)
- 👥 identify speakers with pyannote.audio
- 🤖 summarize text using LLMs (Ollama, OpenAI, or none)

---

## 🚀 Features

### Core
- Convert media into clean audio (`wav`, `mp3`, `aac`, …)
- Extract audio from video
- Resample (`--ar 16000`) and downmix (`--ac 1`) for STT‑ready audio
- Normalize loudness (EBU R128, loudnorm, peak)

### Optional AI Extensions
- **Whisper / Faster‑Whisper**: local speech‑to‑text transcription (GPU or CPU)
- **pyannote.audio**: speaker diarization
- **Ollama REST API**: local summarization with Llama/Mistral/Phi‑3  
- **OpenAI API**: optional transcription or LLM summaries if API key is supplied

---

## ⚙️ Installation

### CLI only (default)
```bash
uv pip install .
```

### CLI + Web API
```bash
uv pip install ".[web]"
```

---

## 🛠️ Configuration

Runtime behavior is controlled via `.env` or environment variables. Examples:

**Local GPU transcription with Ollama:**
```env
WHISPER_BACKEND=local
WHISPER_MODEL=medium
WHISPER_DEVICE=cuda
LLM_BACKEND=ollama
OLLAMA_MODEL=llama3
```

**Cloud transcription + summaries with OpenAI:**
```env
WHISPER_BACKEND=openai
LLM_BACKEND=openai
OPENAI_API_KEY=sk-xxxx
```

---

## 🎮 Usage

### CLI

Convert file:
```bash
lunanotes convert input.mkv --to WAV --ar 16000 --ac MONO
```

Normalize audio:
```bash
lunanotes normalize input.wav --mode LOUDNORM
```

Transcribe:
```bash
lunanotes transcribe-file input.wav
```

Transcribe + summarize:
```bash
lunanotes transcribe-file input.wav --summarize
```

### Web API (with `[web]` extra)
Start server:
```bash
uv run uvicorn api.server:app --reload
```

Endpoints:
- `POST /convert`
- `POST /transcribe`
- `POST /summarize`

---

## 🔮 Roadmap
- [ ] Chunking for long recordings
- [ ] Extra API endpoints (`/diarize`)
- [ ] Output options (`--out transcript.json / notes.txt`)
- [ ] Integration hooks for automation (Nextcloud, n8n, etc.)
- [ ] Searchable transcript storage (Meilisearch / Elasticsearch)