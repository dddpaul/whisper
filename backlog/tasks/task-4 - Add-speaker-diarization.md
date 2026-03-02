---
id: TASK-4
title: Add speaker diarization
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 10:50'
updated_date: '2026-02-27 12:02'
labels: []
dependencies:
  - TASK-3
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Add pyannote-based speaker diarization to transcribe.py. Assign speaker labels (SPEAKER_01, SPEAKER_02, etc.) to each transcription segment. Add --speakers N flag with default 2.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each segment in output is prefixed with a speaker label (SPEAKER_01, SPEAKER_02)
- [x] #2 --speakers N flag sets expected speaker count (default: 2)
- [x] #3 Diarization uses pyannote free HF model
- [x] #4 Running on test_sample.wav produces output with speaker labels
- [x] #5 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `087bdcd` - task-4: Speaker diarization with pyannote via WhisperX

Speaker diarization via WhisperX DiarizationPipeline (pyannote/speaker-diarization-community-1). Output format: SPEAKER_01: text. --speakers N flag defaults to 2. Gated model requires HF terms acceptance.
<!-- SECTION:NOTES:END -->
