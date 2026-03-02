---
id: TASK-9
title: Add HTTP proxy support to preload and transcribe scripts
status: Done
assignee:
  - '@claude'
created_date: '2026-02-27 13:10'
updated_date: '2026-02-27 13:16'
labels: []
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
huggingface_hub v1.0+ switched to httpx with custom HfHubTransport that ignores HTTP_PROXY/HTTPS_PROXY env vars. Use set_client_factory() to configure proxy-aware httpx client. Read proxy vars from whisper.env.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Both scripts configure huggingface_hub client factory with proxy from HTTP_PROXY/HTTPS_PROXY
- [x] #2 Proxy settings loaded from whisper.env via dotenv
- [x] #3 Works without proxy when vars are unset
- [x] #4 Ruff linter passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Commit: `4f44f43` - task-9: HTTP proxy support via huggingface_hub client factory

Configured huggingface_hub set_client_factory() with proxy-aware httpx client in both scripts. Reads HTTPS_PROXY/HTTP_PROXY from whisper.env. No-op when proxy vars are unset. Also added python-dotenv dep to preload_models.py inline metadata.

Commit: `5743616` - task-9: Fix proxy support for huggingface_hub versions

Fixed: HfHubTransport doesn't exist as public API. preload_models.py (v1.5.0) uses set_client_factory with plain httpx.Client(proxy=...). transcribe.py (v0.36.2 via whisperx) uses requests which respects env vars natively — dotenv loading is sufficient.
<!-- SECTION:NOTES:END -->
