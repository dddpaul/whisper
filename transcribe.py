"""Transcribe an audio file using WhisperX with speaker diarization."""

import argparse
import os
import re
import shutil
import sys
import threading
import time
import warnings
from pathlib import Path

# Suppress harmless pyannote warning about torchcodec (not needed on macOS)
warnings.filterwarnings("ignore", module="pyannote.audio.core.io")

from dotenv import load_dotenv  # noqa: E402

load_dotenv("whisper.env")

# Ensure ffmpeg is on PATH (use imageio-ffmpeg bundled binary as fallback)
if not shutil.which("ffmpeg"):
    try:
        import imageio_ffmpeg

        ffmpeg_dir = str(Path(imageio_ffmpeg.get_ffmpeg_exe()).parent)
        os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ.get("PATH", "")
    except ImportError:
        pass

import torch  # noqa: E402
import whisperx  # noqa: E402, I001
from whisperx.diarize import DiarizationPipeline, assign_word_speakers  # noqa: E402

DEFAULT_MODEL = "base"
DEFAULT_SPEAKERS = 2
SUPPORTED_FORMATS = {".m4a", ".wav", ".mp3"}


def format_timestamp(seconds: float) -> str:
    """Format seconds as MM:SS."""
    minutes = int(seconds) // 60
    secs = int(seconds) % 60
    return f"{minutes:02d}:{secs:02d}"


def normalize_speaker_label(label: str) -> str:
    """Convert pyannote labels to SPEAKER_01 format."""
    match = re.search(r"(\d+)", label)
    if match:
        num = int(match.group(1))
        # pyannote uses 0-based, we want 1-based
        if label.startswith("SPEAKER_"):
            return f"SPEAKER_{num + 1:02d}"
        return f"SPEAKER_{num:02d}"
    return label


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Transcribe audio with speaker diarization using WhisperX.",
    )
    parser.add_argument("audio_file", help="Path to the audio file")
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Whisper model name (default: {DEFAULT_MODEL})",
    )
    parser.add_argument(
        "--speakers",
        type=int,
        default=DEFAULT_SPEAKERS,
        help=f"Number of speakers (default: {DEFAULT_SPEAKERS})",
    )
    parser.add_argument(
        "--output",
        help="Output file path (default: <audio_file>.txt)",
    )
    return parser.parse_args(argv)


def main() -> None:
    args = parse_args()

    audio_path = Path(args.audio_file)
    if not audio_path.exists():
        print(f"Error: file not found: {audio_path}", file=sys.stderr)
        sys.exit(1)

    suffix = audio_path.suffix.lower()
    if suffix not in SUPPORTED_FORMATS:
        formats = ", ".join(sorted(SUPPORTED_FORMATS))
        print(
            f"Error: unsupported format '{suffix}'. Supported formats: {formats}",
            file=sys.stderr,
        )
        sys.exit(1)

    output_path = Path(args.output) if args.output else audio_path.with_suffix(".txt")

    hf_token = os.environ.get("HF_TOKEN")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    compute_type = "float16" if device == "cuda" else "int8"
    if device == "cuda":
        gpu_name = torch.cuda.get_device_name(0)
        print(f"Using GPU: {gpu_name}", file=sys.stderr)
    else:
        print("Using CPU (no CUDA GPU detected)", file=sys.stderr)

    print("Loading audio...", file=sys.stderr)
    audio = whisperx.load_audio(str(audio_path))

    print(f"Loading WhisperX model ({args.model})...", file=sys.stderr)
    model = whisperx.load_model(
        args.model,
        device=device,
        compute_type=compute_type,
        language="ru",
    )

    print("Transcribing...", file=sys.stderr)
    result = model.transcribe(audio, batch_size=4, language="ru", print_progress=True)

    print("Running speaker diarization...", file=sys.stderr)
    try:
        diarize_model = DiarizationPipeline(token=hf_token, device=device)
    except Exception as exc:
        if "gated" in str(exc).lower() or "403" in str(exc):
            print(
                "Error: pyannote model access denied. Accept terms at"
                " https://hf.co/pyannote/speaker-diarization-community-1"
                " and set HF_TOKEN in whisper.env",
                file=sys.stderr,
            )
            sys.exit(1)
        raise

    done_event = threading.Event()
    start_time = time.monotonic()

    def _elapsed_printer() -> None:
        while not done_event.wait(timeout=30):
            mins = int(time.monotonic() - start_time) // 60
            secs = int(time.monotonic() - start_time) % 60
            print(
                f"Running speaker diarization... ({mins}m{secs:02d}s elapsed)",
                file=sys.stderr,
            )

    timer = threading.Thread(target=_elapsed_printer, daemon=True)
    timer.start()
    diarize_segments = diarize_model(audio, num_speakers=args.speakers)
    done_event.set()
    timer.join()
    result = assign_word_speakers(diarize_segments, result)

    lines: list[str] = []
    for seg in result.get("segments", []):
        speaker = normalize_speaker_label(seg.get("speaker", "UNKNOWN"))
        text = seg.get("text", "").strip()
        if text:
            start = format_timestamp(seg.get("start", 0.0))
            end = format_timestamp(seg.get("end", 0.0))
            line = f"[{start} - {end}] {speaker}: {text}"
            lines.append(line)

    transcript = "\n".join(lines)
    print(transcript)
    output_path.write_text(transcript + "\n", encoding="utf-8")
    print(f"\nSaved to {output_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
