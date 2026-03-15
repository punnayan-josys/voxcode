# voxcode

**Simple voice input for developers.** Speak your code prompts and have them instantly transcribed—no cloud, no accounts, completely private.

Designed for developers who want to use voice with AI tools like Claude without sending audio to external servers.

## Why voxcode?

- **100% local & offline.** Audio never leaves your machine. Whisper runs on your CPU.
- **Privacy-first.** No tracking, no cloud API calls, no logs.
- **Fast feedback loop.** Speak, edit if needed, send. <500ms perceived latency.
- **Pipe-friendly.** Output goes to stdout, so `vox --code | claude` just works.
- **Edit before sending.** See the transcription, fix any errors, then send—or retry and speak again.

## How it works

1. **Record.** Speak into your microphone. Press Enter when done.
2. **Transcribe.** Whisper processes your audio locally in seconds.
3. **Review.** See the transcript and choose: send, edit, or retry.
4. **Pipe or output.** The text goes to stdout—into Claude, a file, or your clipboard.

## Getting started

### Quick start (from this repo, for contributors)

```bash
# Clone the repo
git clone https://github.com/punnayan-josys/voxcode
cd voxcode

# Set up Python environment
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Run it
vox --code
```

The first run downloads Whisper (~1GB). After that, everything runs offline.

### Installation (coming soon)

- **Homebrew** – `brew tap punnayan-josys/voxcode && brew install voxcode` (macOS)
- **pip** – `pipx install voxcode` (any OS with Python 3.9+)

## Usage

### Basic

```bash
vox
```

Speak your prompt, press Enter. Transcript appears; choose: send, edit, or retry.

### With code vocabulary (better for dev terms)

```bash
vox --code
```

Whisper gets hints about Golang, Redis, API, etc. Better recognition for technical language.

### Pipe to Claude

```bash
vox --code | claude
```

Speak → edit → send → Claude responds, all in your terminal.

### Copy to clipboard

```bash
vox --copy
```

Transcript is copied instead of printed.

### Change language or model

```bash
vox --lang ja              # Japanese
vox --model small.en       # Larger (better) model; slower
vox --lang es --code       # Spanish with code vocabulary
```

## What happens

1. **Record:** Sounddevice captures 20ms audio frames at 16kHz.
2. **Transcribe:** Faster-Whisper processes the full audio locally with `vad_filter=True` (silence removal).
3. **Review:** Rich terminal UI shows transcript and prompts send/edit/retry.
4. **Output:** Final text goes to stdout (or clipboard with `--copy`).

All audio stays on your machine. No network calls except for the initial Whisper model download.

## Config (optional)

Create `~/.voxcode/config.toml`:

```toml
model_name = "base.en"
language = "auto"
enable_code_vocabulary = true
```

- `model_name` – Whisper model (`base.en`, `small.en`, `medium.en`, etc.). Larger = better accuracy, slower.
- `language` – `auto` or language code (`en`, `ja`, `es`, etc.).
- `enable_code_vocabulary` – `true` or `false`. Helps recognize dev terms.

## Requirements

- Microphone
- Python 3.9+ (if installing from source or pip)
- ~1GB disk for Whisper model (one-time download)

## Architecture

```
Microphone
    ↓
Sounddevice (20ms frames)
    ↓
Faster-Whisper (local, CPU)
    ↓
Silero VAD (silence removal)
    ↓
Transcript + Review UI
    ↓
stdout / pipe / clipboard
```

No intermediate services. No telemetry.

## Troubleshooting

**"Microphone not detected?"**
- Check system audio permissions (macOS: Settings → Privacy & Security → Microphone).
- Adjust microphone input in System Preferences if you have multiple devices.

**"Transcription is slow?"**
- First run downloads the model—this is normal.
- Use `model_name = "base.en"` in config (fastest); `small.en` is slower but more accurate.

**"Transcript is wrong?"**
- Use **[e]** to edit before sending. It's built in.
- Use `--code` for better recognition of technical terms.
- Speak clearly and reduce background noise.

## Contributing

This is an open-source project. Contributions welcome—issues, PRs, or feedback on GitHub.

## License

MIT. Free to use, modify, distribute.

---

**Ready to try it?** Clone the repo and run `pip install -e .` then `vox --code`. First run takes ~2 minutes (Whisper download). After that, speaking to text is instant and offline.
