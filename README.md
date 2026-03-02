# speech-to-text

CLI tool for transcribing audio files to text with speaker diarization, optimized for Russian-language meetings. Built on [WhisperX](https://github.com/m-bain/whisperX) and [pyannote.audio](https://github.com/pyannote/pyannote-audio).

## Output format

```
[00:03 - 00:12] SPEAKER_01: Добрый день, начнём совещание.
[00:12 - 00:18] SPEAKER_02: Да, давайте обсудим первый вопрос.
```

## Prerequisites

- Python 3.11
- [uv](https://docs.astral.sh/uv/) package manager
- Hugging Face account with access to pyannote models (free)

### Hugging Face setup

Speaker diarization uses gated pyannote models. One-time setup:

1. Create a [Hugging Face](https://huggingface.co) account
2. Generate a read token at https://huggingface.co/settings/tokens
3. Accept terms for [pyannote/speaker-diarization-3.1](https://huggingface.co/pyannote/speaker-diarization-3.1) and [pyannote/segmentation-3.0](https://huggingface.co/pyannote/segmentation-3.0)
4. Create `whisper.env` in the project root:
   ```
   HF_TOKEN=hf_your_token_here
   ```

## Installation

```bash
uv sync
```

### Pre-download models (optional)

Download all models ahead of time to avoid delays on first run:

```bash
uv run preload_models.py
```

Or download specific models:

```bash
uv run preload_models.py base medium large-v3 diarize
```

## Usage

```bash
uv run transcribe.py recording.m4a
```

This transcribes the audio and saves the result to `recording.txt`.

### Options

```
uv run transcribe.py <audio_file> [--model MODEL] [--speakers N] [--output PATH]
```

| Flag | Default | Description |
|---|---|---|
| `--model` | `base` | Whisper model size (`base`, `medium`, `large-v3`) |
| `--speakers` | `2` | Expected number of speakers |
| `--output` | `<input>.txt` | Output file path |

### Examples

```bash
# Use large model for better accuracy
uv run transcribe.py meeting.wav --model large-v3

# Three-speaker meeting with custom output
uv run transcribe.py call.m4a --speakers 3 --output transcript.txt
```

## Supported formats

`.m4a`, `.wav`, `.mp3`

## Device support

CUDA GPU is auto-detected and used when available (float16). Falls back to CPU (int8).
