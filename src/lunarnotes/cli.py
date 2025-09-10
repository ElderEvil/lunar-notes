from pathlib import Path

import typer
from enums import AudioFormat, Channels, Codec
from src.lunarnotes.core import audio, summarize, transcribe
from src.lunarnotes.core.config import settings

app = typer.Typer(help="🌙📝 LunaNotes — FFmpeg-first CLI toolkit")


@app.command()
def convert(
    filename: str,
    *,
    to: AudioFormat = AudioFormat.WAV,
    ar: int = 16000,
    ac: Channels = Channels.MONO,
    codec: Codec = Codec.PCM_S16LE,
):
    """Convert file from input/ to output/."""
    input_path = settings.INPUT_DIR / filename
    output_file = audio.extract_audio(input_path, to, codec, ar, ac)

    # Move to output folder if not already
    out_path = settings.OUTPUT_DIR / Path(output_file).name
    Path(output_file).replace(out_path)

    typer.echo(f"✅ Saved to {out_path}")


@app.command()
def transcribe_file(
    filename: str,
    *,
    summarize_output: bool = typer.Option(False, "--summarize", help="Also summarize text"),  # noqa: FBT003
):
    """Transcribe file from input/, save transcript into output/."""
    input_path = settings.INPUT_DIR / filename
    result = transcribe.transcribe(str(input_path))

    # Save transcript
    out_path = settings.OUTPUT_DIR / (Path(filename).stem + ".txt")
    out_path.write_text(result["text"], encoding="utf-8")

    typer.echo(f"📝 Transcript written to {out_path}")

    if summarize_output:
        summary = summarize.summarize(result["text"])
        summary_path = settings.OUTPUT_DIR / (Path(filename).stem + "_summary.txt")
        summary_path.write_text(summary, encoding="utf-8")
        typer.echo(f"📌 Summary written to {summary_path}")
