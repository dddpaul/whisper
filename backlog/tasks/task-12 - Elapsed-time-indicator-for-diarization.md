---
id: TASK-12
title: Elapsed-time indicator for diarization
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 13:41'
updated_date: '2026-02-27 13:42'
labels: []
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Print periodic elapsed-time updates during speaker diarization so the user knows the process is alive
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 During diarization, stderr shows elapsed time updates every 30 seconds
- [x] #2 Format: 'Running speaker diarization... (Xm elapsed)'
- [x] #3 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `0bc53f6` - task-12: Elapsed-time indicator during diarization

Elapsed-time indicator prints to stderr every 30s during diarization. Uses threading.Event with monotonic clock.
<!-- SECTION:NOTES:END -->
