---
id: doc-1
title: Project Overview
type: overview
created_date: '2026-02-27 10:49'
---

## Goal

CLI tool that transcribes audio files to text with speaker diarization, optimized for Russian-language meetings. Produces plain-text transcripts with timestamps and speaker labels.

## Tech Stack

- **Language:** Python 3.11 (managed with uv)
- **Transcription:** WhisperX (faster-whisper backend, configurable model size)
- **Diarization:** pyannote.audio (via Hugging Face, free community models)
- **Audio support:** .m4a, .wav, .mp3
- **Linter/formatter:** ruff
- **Device:** Auto-detects CUDA GPU, falls back to CPU (int8)

## Architecture

Single CLI script (`transcribe.py`) that:
1. Loads audio file via WhisperX
2. Runs WhisperX transcription (Russian, configurable model)
3. Runs speaker diarization (pyannote) with elapsed-time progress indicator
4. Assigns speakers to segments
5. Writes formatted `.txt` output with `[MM:SS - MM:SS] SPEAKER_01: text` format

Separate utility script (`preload_models.py`) downloads models ahead of time with HTTP proxy support.

HF token loaded from `whisper.env` at startup.

## Scope

**In:** Transcription, diarization, timestamps, CLI with configurable model/speaker count/output path, model preloading, GPU auto-detection, proxy support.
**Out:** GUI, streaming, translation, audio preprocessing, multi-language, custom speaker names.

## Completed Tasks

1. **TASK-1:** Project setup (pyproject.toml, uv, whisperx)
2. **TASK-2:** Download test audio sample
3. **TASK-3:** Basic transcription (transcribe.py, Russian STT)
4. **TASK-4:** Speaker diarization (pyannote, --speakers flag)
5. **TASK-5:** Timestamps and output formatting
6. **TASK-6:** CLI polish (argparse, --output, --help, error handling)
7. **TASK-8:** Model preload script (preload_models.py)
8. **TASK-9:** HTTP proxy support for preload and transcribe scripts
9. **TASK-10:** Transcription progress bar
10. **TASK-11:** Diarization model added to preload script
11. **TASK-12:** Elapsed-time indicator for diarization
12. **TASK-13:** Auto-detect CUDA GPU for transcription
