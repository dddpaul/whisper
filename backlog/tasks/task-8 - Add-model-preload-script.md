---
id: TASK-8
title: Add model preload script
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 12:41'
updated_date: '2026-02-27 12:56'
labels: []
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Create preload_models.py that pre-downloads WhisperX models to the HuggingFace cache for offline use. Accepts model names as arguments or downloads base by default.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 preload_models.py downloads specified models to HF cache
- [x] #2 Running `uv run preload_models.py` with no args downloads all models (base, medium, large-v3)
- [x] #3 Running `uv run preload_models.py base` downloads only base
- [x] #4 Prints progress to stderr
- [x] #5 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `37b9840` - task-8: WhisperX model preload script

Implemented preload_models.py with PEP 723 inline metadata. Uses faster_whisper.utils.download_model to cache models. Defaults to base, medium, large-v3. All progress printed to stderr.

Reopened: download_model used disabled_tqdm, model weights were not actually downloaded. Switching to huggingface_hub.snapshot_download with progress bars.

Fixed: switched from faster_whisper.utils.download_model (disabled tqdm) to huggingface_hub.snapshot_download with progress bars enabled.
<!-- SECTION:NOTES:END -->
