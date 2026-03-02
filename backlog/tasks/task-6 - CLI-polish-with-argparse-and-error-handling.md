---
id: TASK-6
title: CLI polish with argparse and error handling
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 10:50'
updated_date: '2026-02-27 12:09'
labels: []
dependencies:
  - TASK-5
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Add proper argparse CLI with --speakers, --output, and --help. Add error handling for missing files, unsupported formats. Exit with non-zero code on errors.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 --output PATH flag overrides output file location
- [x] #2 --help prints usage information
- [x] #3 Exits with non-zero code and clear error message on missing file
- [x] #4 Exits with non-zero code and clear error message on unsupported format
- [x] #5 Supports .m4a, .wav, .mp3 input formats
- [x] #6 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `13701bd` - task-6: argparse CLI with --output, --help, and format validation

Replaced manual sys.argv parsing with argparse. Added --output flag for custom output path, --help for usage info, format validation for .m4a/.wav/.mp3 with clear error messages, and non-zero exit codes on all error paths. Ruff passes.
<!-- SECTION:NOTES:END -->
