---
id: TASK-5
title: Add timestamps and output formatting
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 10:50'
updated_date: '2026-02-27 12:04'
labels: []
dependencies:
  - TASK-4
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Format transcript output as plain text with timestamps and speaker labels. Each line: [MM:SS - MM:SS] SPEAKER_01: text. Save output to .txt file with same name as input.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each segment includes start and end timestamps in [MM:SS - MM:SS] format
- [x] #2 Output format is: [MM:SS - MM:SS] SPEAKER_XX: text
- [x] #3 Output is saved to .txt file alongside input (e.g. test_sample.txt)
- [x] #4 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `f0e4bb0` - task-5: Timestamped speaker-labeled transcript output saved to .txt

Commit: f0e4bb0 - task-5: Timestamped speaker-labeled transcript output saved to .txt

Added format_timestamp() to convert seconds to MM:SS. Output format: [MM:SS - MM:SS] SPEAKER_XX: text. Transcript saved to .txt file alongside input audio file.
<!-- SECTION:NOTES:END -->
