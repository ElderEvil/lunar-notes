import shlex
import subprocess
from pathlib import Path

from src.lunarnotes.core.config import settings
from src.lunarnotes.enums import AudioFormat, Channels, Codec, NormalizeMode


def run_ffmpeg(cmd: list[str]) -> None:
    cmd[0] = settings.FFMPEG_BIN  # enforce ffmpeg from config, no arbitrary binaries
    print("⚡ Running:", shlex.join(cmd))
    subprocess.run(cmd, check=True, text=True)  # noqa: S603 safe ffmpeg call only


def to_wav(input_file: str, ar: int = 16000, ac: Channels = Channels.MONO) -> str:
    input_path = Path(input_file)
    output_file = input_path.with_suffix(".wav")

    cmd = ["ffmpeg", "-i", str(input_path), "-ar", str(ar), "-ac", ac.value, str(output_file), "-y"]
    run_ffmpeg(cmd)
    return str(output_file)


def extract_audio(
    input_file: str,
    to: AudioFormat = AudioFormat.AAC,
    codec: Codec = Codec.COPY,
    ar: int | None = None,
    ac: Channels | None = None,
) -> str:
    input_path = Path(input_file)
    output_file = input_path.with_suffix(f".{to}")

    cmd = ["ffmpeg", "-i", str(input_path), "-vn", "-acodec", codec.value]
    if ar:
        cmd += ["-ar", str(ar)]
    if ac:
        cmd += ["-ac", ac.value]
    cmd += [str(output_file), "-y"]

    run_ffmpeg(cmd)
    return str(output_file)


def normalize_audio(input_file: str, mode: NormalizeMode = NormalizeMode.LOUDNORM) -> str:
    input_path = Path(input_file)
    output_file = input_path.with_name(input_path.stem + f"_norm.{input_path.suffix[1:]}")

    if mode == NormalizeMode.EBU_R128:
        cmd = ["ffmpeg", "-i", str(input_path), "-filter:a", "loudnorm=I=-23:LRA=7:TP=-2", str(output_file), "-y"]
    elif mode == NormalizeMode.PEAK:
        cmd = ["ffmpeg", "-i", str(input_path), "-af", "dynaudnorm", str(output_file), "-y"]
    else:  # loudnorm default
        cmd = ["ffmpeg", "-i", str(input_path), "-af", "loudnorm", str(output_file), "-y"]

    run_ffmpeg(cmd)
    return str(output_file)
