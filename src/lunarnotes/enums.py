from enum import StrEnum


class AudioFormat(StrEnum):
    WAV = "wav"
    MP3 = "mp3"
    FLAC = "flac"
    AAC = "aac"


class VideoFormat(StrEnum):
    MP4 = "mp4"
    MKV = "mkv"
    MOV = "mov"


class Codec(StrEnum):
    COPY = "copy"  # no re-encoding
    PCM_S16LE = "pcm_s16le"
    LIBMP3LAME = "libmp3lame"
    AAC = "aac"


class Channels(StrEnum):
    MONO = "1"
    STEREO = "2"


class NormalizeMode(StrEnum):
    EBU_R128 = "ebu_r128"
    PEAK = "peak"
    LOUDNORM = "loudnorm"
