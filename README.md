# voxcode

Simple voice transcription: record → transcribe once → send/edit/retry → stdout. Fully offline, pipe-friendly.

## Install

### macOS (recommended)

```bash
brew tap YOUR_GITHUB_USERNAME/voxcode
brew install voxcode
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username. (You need a separate repo `homebrew-voxcode` with the formula; see [homebrew/README.md](homebrew/README.md).)

Then run `vox`. First run downloads the Whisper model (~1GB); after that it runs offline.

### Python (any OS)

```bash
pipx install voxcode
```

Or with pip (use a venv):

```bash
pip install voxcode
```

### From source (developers)

From the project root (folder with `pyproject.toml` and `voxcode/`):

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
vox --code
```

## How to use

1. **Start vox** (use `--code` for dev terms like Redis, Golang, API):
   ```bash
   vox
   vox --code
   ```

2. **Record**
   - **Terminal:** Speak, then press **Enter** to stop.
   - When piped (e.g. `vox | claude`), same: Enter to stop.

3. After transcription you see:
   ```text
   Transcript: <your text>
   [enter] send  [e] edit  [r] retry
   >
   ```
   - **Enter** – send the transcript to stdout (or the next command if piped).
   - **e** – edit the text, then send.
   - **r** – retry (record again).

4. **Pipe to another command:**
   ```bash
   vox --code | claude
   ```
   Status goes to stderr; only the transcript you send goes to stdout.

## Commands

| Command | What it does |
|--------|----------------|
| `vox` | Record (Enter to stop), transcribe once, send/edit/retry, print to stdout. |
| `vox --code` | Same, with code-aware vocabulary. |
| `vox --code \| claude` | Send transcript to `claude` when you press Enter. |
| `vox --copy` | Copy sent transcript to the clipboard. |
| `vox --lang en` | Force language (e.g. `ja`, `es`). |
| `vox --model small.en` | Use a different Whisper model (better accuracy, slower). |

## Config

Optional: `~/.voxcode/config.toml`

```toml
model_name = "base.en"
language = "auto"
enable_code_vocabulary = true
```

## Requirements

- Microphone
- ~1GB disk for Whisper `base.en` (first run)

## Publishing

- **PyPI:** `python -m build && twine upload dist/*`
- **Homebrew:** See [homebrew/README.md](homebrew/README.md) for the formula and release steps.
