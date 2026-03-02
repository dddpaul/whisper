---
id: TASK-13
title: Auto-detect CUDA GPU for transcription
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 13:44'
updated_date: '2026-02-27 13:46'
labels: []
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Auto-detect CUDA GPU and use it for both transcription and diarization. Falls back to CPU when unavailable.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Device auto-detected: uses cuda when torch.cuda.is_available(), otherwise cpu
- [x] #2 Compute type is float16 on GPU, int8 on CPU
- [x] #3 Device name printed to stderr at startup
- [x] #4 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `f54c2a5` - task-13: Auto-detect CUDA GPU for transcription and diarization

Auto-detects CUDA via torch.cuda.is_available(). Uses float16 on GPU, int8 on CPU. Prints GPU name to stderr.
<!-- SECTION:NOTES:END -->
