---
id: doc-1
title: Project Overview
type: overview
created_date: '2026-02-27 10:49'
---

## Goal

CLI tool that transcribes audio files to text with speaker diarization, optimized for Russian-language meetings. Produces plain-text transcripts with timestamps and speaker labels.

## Tech Stack

- **Language:** Python (managed with uv)
- **Transcription:** WhisperX (large-v3 model)
- **Diarization:** pyannote.audio (via Hugging Face, free models)
- **Audio support:** .m4a, .wav, .mp3

## Architecture

Single CLI script (`transcribe.py`) that:
1. Loads audio file
2. Runs WhisperX transcription (Russian, large-v3)
3. Performs forced alignment
4. Runs speaker diarization (pyannote)
5. Assigns speakers to segments
6. Writes formatted `.txt` output

HF token loaded from `whisper.env` at startup.

## Scope

**In:** Transcription, diarization, timestamps, CLI with configurable speaker count and output path.
**Out:** GUI, streaming, translation, audio preprocessing, multi-language, custom speaker names.

## Task Dependency Graph

1. **task-1:** Project setup (pyproject.toml, uv, whisperx) — no deps
2. **task-2:** Download test sample — no deps
3. **task-3:** Basic transcription (transcribe.py, Russian STT) — depends on task-1, task-2
4. **task-4:** Speaker diarization (pyannote, --speakers flag) — depends on task-3
5. **task-5:** Timestamps and output formatting — depends on task-4
6. **task-6:** CLI polish (argparse, --output, --help, error handling) — depends on task-5
