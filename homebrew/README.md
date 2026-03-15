# Homebrew tap for voxcode

This folder holds the **formula template** for installing voxcode via Homebrew. The formula itself lives in a separate repo: `homebrew-voxcode`.

## One-time setup

1. **Create the tap repo on GitHub**
   - Repo name: `homebrew-voxcode`
   - Example: `https://github.com/YOUR_USERNAME/homebrew-voxcode`

2. **Clone it**
   ```bash
   git clone https://github.com/YOUR_USERNAME/homebrew-voxcode
   cd homebrew-voxcode
   ```

3. **Copy the formula**
   ```bash
   mkdir -p Formula
   cp /path/to/voxcode/homebrew/Formula/voxcode.rb Formula/
   ```

4. **Edit `Formula/voxcode.rb`**
   - Set `homepage` and `url` to your voxcode repo and release URL.
   - After building the binary (see below), set `sha256` to the checksum of the release asset.

5. **Push**
   ```bash
   git add Formula/voxcode.rb
   git commit -m "Add voxcode formula"
   git push
   ```

Users then run:
```bash
brew tap YOUR_USERNAME/voxcode
brew install voxcode
```

## Releasing a new version

1. **Tag and release** in the main voxcode repo (e.g. `v0.1.0`).

2. **Build a macOS binary** (from voxcode repo root):
   ```bash
   pip install pyinstaller
   pyinstaller --onefile -n vox voxcode/main.py
   mv dist/vox voxcode-macos
   ```

3. **Upload** `voxcode-macos` as an asset on the GitHub release.

4. **Checksum**
   ```bash
   shasum -a 256 voxcode-macos
   ```

5. **Update the formula** in `homebrew-voxcode`:
   - `url` → new release asset URL
   - `sha256` → value from step 4
   - `version` → e.g. `"0.1.0"`

6. **Commit and push** the tap repo. Users run `brew upgrade voxcode`.
