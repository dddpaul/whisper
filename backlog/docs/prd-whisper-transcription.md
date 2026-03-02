# PRD: WhisperX Audio Transcription Tool

## Introduction

A CLI tool that transcribes audio files to text using WhisperX, with speaker diarization to attribute speech to individual participants. The tool is optimized for Russian-language meetings and produces plain-text transcripts with speaker labels and timestamps.

## Goals

- Transcribe audio files to text with high accuracy for Russian speech
- Identify and label speakers in the transcript (diarization)
- Produce readable plain-text output with timestamps and speaker labels
- Be reusable across different audio files via CLI arguments
- Use only free, publicly available models from Hugging Face

## User Stories

### US-001: Project setup with uv and whisperx
**Description:** As a developer, I need the Python project initialized with uv and whisperx so that all dependencies are locked and reproducible.

**Acceptance Criteria:**
- [ ] `pyproject.toml` created with project metadata and whisperx dependency
- [ ] `uv sync` installs all dependencies without errors
- [ ] `uv run python -c "import whisperx"` succeeds

### US-002: Transcribe a single audio file
**Description:** As a user, I want to run a CLI command on an audio file so that I get a text transcription.

**Acceptance Criteria:**
- [ ] Running `uv run transcribe.py test_sample.wav` produces a transcript
- [ ] Transcript contains recognizable Russian text from the audio
- [ ] Output is saved to a `.txt` file (same name as input, e.g. `test_sample.txt`)
- [ ] Progress or status is printed to stderr during processing

### US-003: Speaker diarization
**Description:** As a user, I want each line of the transcript attributed to a speaker so that I can tell who said what.

**Acceptance Criteria:**
- [ ] Each segment in the output is prefixed with a speaker label (e.g. `SPEAKER_01`, `SPEAKER_02`)
- [ ] Speaker count is configurable via `--speakers N` flag (default: 2)
- [ ] Diarization uses a free Hugging Face model (pyannote or equivalent)

### US-004: Timestamps in output
**Description:** As a user, I want timestamps on each segment so that I can locate specific moments in the audio.

**Acceptance Criteria:**
- [ ] Each segment includes start and end timestamps in `[MM:SS - MM:SS]` format
- [ ] Timestamps align with actual audio content

### US-005: Reusable CLI with configurable options
**Description:** As a user, I want to pass different audio files and options to the tool so that I can reuse it across projects.

**Acceptance Criteria:**
- [ ] Accepts audio file path as positional argument
- [ ] `--speakers N` flag to set expected speaker count (default: 2)
- [ ] `--output PATH` flag to override output file location
- [ ] `--help` prints usage information
- [ ] Exits with non-zero code and clear error on invalid input (missing file, unsupported format)

## Functional Requirements

- FR-1: Accept an audio file path as CLI input (support at minimum `.m4a`, `.wav`, `.mp3` formats)
- FR-2: Load and run a WhisperX model for Russian speech recognition
- FR-3: Perform forced alignment on transcription segments
- FR-4: Run speaker diarization with configurable speaker count (default: 2)
- FR-5: Assign speaker labels to each transcription segment
- FR-6: Write output as plain text with format: `[MM:SS - MM:SS] SPEAKER_01: text`
- FR-7: Save output to a `.txt` file alongside the input file (or at `--output` path)
- FR-8: Print processing progress to stderr

## Non-Goals

- No GUI or web interface
- No real-time / streaming transcription
- No translation (Russian to English or other languages)
- No audio preprocessing (noise reduction, normalization)
- No support for multiple languages within one file
- No custom speaker name assignment (just `SPEAKER_01`, `SPEAKER_02`, etc.)

## Technical Considerations

- **WhisperX** handles transcription, alignment, and integrates with diarization
- **pyannote.audio** (via Hugging Face) is the standard diarization backend for WhisperX; requires a Hugging Face token with accepted model terms
- **Model selection:** Default to `large-v3` whisper model for best Russian accuracy
- **Compute:** WhisperX supports both CPU and CUDA GPU; the tool should auto-detect available device
- **Memory:** Large audio files (~41MB) may require chunked processing; WhisperX handles this internally
- **Dependencies:** whisperx, torch, pyannote.audio — all available via PyPI / Hugging Face

## Test Data

- **Development:** Download a short public Russian speech sample (~30-60 seconds, 2 speakers) for fast iteration. Save as `test_sample.wav` (gitignored).

## Success Metrics

- Test sample transcribed with recognizable Russian text
- Two speakers correctly identified and labeled in output
- Tool runs successfully on a new audio file without code changes
- Total processing completes without out-of-memory errors

## Prerequisites: Hugging Face Token Setup

Speaker diarization requires a Hugging Face token with access to pyannote models. Before running the tool:

1. Create a Hugging Face account at https://huggingface.co
2. Generate an access token at https://huggingface.co/settings/tokens (type: `Read`)
3. Accept the model terms for these models:
   - https://huggingface.co/pyannote/speaker-diarization-3.1
   - https://huggingface.co/pyannote/segmentation-3.0
4. Place the token in `whisper.env` (gitignored) as: `HF_TOKEN=hf_...`
5. The CLI tool must load `whisper.env` automatically at startup

## Open Questions

None — all decisions resolved.
