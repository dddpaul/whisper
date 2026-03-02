---
id: TASK-3
title: Basic audio transcription with WhisperX
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 10:49'
updated_date: '2026-02-27 11:54'
labels: []
dependencies:
  - TASK-1
  - TASK-2
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Create transcribe.py that loads an audio file, runs WhisperX transcription for Russian, and prints the raw text output. Load HF token from whisper.env using python-dotenv. Default model is 'base' for fast dev iteration; use --model large-v3 for final validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 transcribe.py accepts an audio file path as positional CLI argument
- [x] #2 Running uv run transcribe.py test_sample.wav produces Russian text output
- [x] #3 HF token is loaded from whisper.env automatically at startup
- [x] #4 Progress or status is printed to stderr during processing
- [x] #5 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `13dc8f2` - task-3: Add transcribe script

Uses 'base' model by default for fast dev. --model flag added to switch models (use large-v3 for final validation). torchcodec warning is harmless.

Commit: `5b67d12` - task-3: Update tasks with base model
<!-- SECTION:NOTES:END -->
