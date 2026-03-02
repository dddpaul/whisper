---
id: TASK-11
title: Add diarization model to preload script
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 13:35'
updated_date: '2026-02-27 13:36'
labels: []
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Add pyannote/speaker-diarization-community-1 to preload_models.py. Download it alongside whisper models by default. Requires HF_TOKEN from whisper.env (gated model).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 preload_models.py downloads pyannote diarization model to HF cache
- [x] #2 Diarization model included in default (no-args) download
- [x] #3 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `901b685` - task-11: Preload diarization model alongside whisper models

Added 'diarize' as a model name that downloads pyannote/speaker-diarization-community-1. Included in default no-args download. Requires HF_TOKEN for gated model access.
<!-- SECTION:NOTES:END -->
