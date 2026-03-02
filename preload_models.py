# /// script
# requires-python = ">=3.11,<3.12"
# dependencies = [
#     "huggingface-hub",
#     "python-dotenv",
# ]
# ///
"""Pre-download WhisperX (faster-whisper) models to the HuggingFace cache."""

import os
import sys

import httpx
from dotenv import load_dotenv
from huggingface_hub import set_client_factory, snapshot_download

load_dotenv("whisper.env")

# huggingface_hub v1.0+ ignores HTTP_PROXY/HTTPS_PROXY env vars.
# Configure proxy explicitly via client factory.
_proxy_url = os.environ.get("HTTPS_PROXY") or os.environ.get("HTTP_PROXY")
if _proxy_url:

    def _proxy_client_factory() -> httpx.Client:
        return httpx.Client(proxy=_proxy_url)

    set_client_factory(_proxy_client_factory)
    print(f"Using proxy: {_proxy_url}", file=sys.stderr)

WHISPER_MODELS = {
    "base": "Systran/faster-whisper-base",
    "medium": "Systran/faster-whisper-medium",
    "large-v3": "Systran/faster-whisper-large-v3",
}

DIARIZE_MODEL = "pyannote/speaker-diarization-community-1"

WHISPER_ALLOW_PATTERNS = [
    "config.json",
    "preprocessor_config.json",
    "model.bin",
    "tokenizer.json",
    "vocabulary.*",
]

ALL_MODELS = list(WHISPER_MODELS) + ["diarize"]


def main() -> None:
    models = sys.argv[1:] if len(sys.argv) > 1 else ALL_MODELS
    hf_token = os.environ.get("HF_TOKEN")

    for name in models:
        if name == "diarize":
            print(
                f"Downloading diarization ({DIARIZE_MODEL})...",
                file=sys.stderr,
            )
            if not hf_token:
                print(
                    "Error: HF_TOKEN required for gated diarization model."
                    " Set it in whisper.env",
                    file=sys.stderr,
                )
                sys.exit(1)
            path = snapshot_download(DIARIZE_MODEL, token=hf_token)
            print(f"  cached at {path}", file=sys.stderr)
            continue

        repo_id = WHISPER_MODELS.get(name)
        if not repo_id:
            available = ", ".join(ALL_MODELS)
            print(
                f"Unknown model: {name}. Available: {available}",
                file=sys.stderr,
            )
            sys.exit(1)

        print(f"Downloading {name} ({repo_id})...", file=sys.stderr)
        path = snapshot_download(
            repo_id, allow_patterns=WHISPER_ALLOW_PATTERNS
        )
        print(f"  cached at {path}", file=sys.stderr)

    print("Done.", file=sys.stderr)


if __name__ == "__main__":
    main()
