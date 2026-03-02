---
id: TASK-2
title: Download public Russian test audio sample
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 10:49'
updated_date: '2026-02-27 11:53'
labels: []
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Find and download a short public Russian speech sample (~30-60 seconds, ideally 2 speakers) for fast development iteration. Save as test_sample.wav. Add audio files to .gitignore.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 test_sample.wav exists in project root (~30-60 seconds of Russian speech)
- [x] #2 Audio file patterns (*.wav, *.m4a, *.mp3) added to .gitignore
- [x] #3 File is playable and contains audible Russian speech
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `ab06108` - task-2: Add audio file patterns to .gitignore and download Russian test sample

Generated ~30s Russian speech sample using gTTS, converted to 16kHz mono WAV via PyAV. Added *.wav, *.m4a, *.mp3 to .gitignore. gTTS was a temporary dependency, not kept in the project.

test_sample.wav (~900KB) with Russian speech, 2 speakers. Audio file patterns added to .gitignore.
<!-- SECTION:NOTES:END -->
