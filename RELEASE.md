# Releasing voxcode

## 1. Bump version

Update version in:

- `pyproject.toml` → `version = "X.Y.Z"`
- `Formula/voxcode.rb` → `version "X.Y.Z"` and in the `url` path (e.g. `v0.1.0` → `vX.Y.Z`)

## 2. Commit and tag

```bash
git add pyproject.toml Formula/voxcode.rb
git commit -m "Release vX.Y.Z"
git tag vX.Y.Z
git push origin main
git push origin vX.Y.Z
```

## 3. Let CI run

Pushing the tag triggers [.github/workflows/release.yml](.github/workflows/release.yml): it builds the macOS binary and uploads it to the GitHub release for that tag.

## 4. Set formula SHA256

Download the release binary and compute its checksum:

```bash
curl -sL -o voxcode-macos "https://github.com/YOUR_GITHUB_USERNAME/voxcode/releases/download/vX.Y.Z/voxcode-macos"
shasum -a 256 voxcode-macos
```

Update `Formula/voxcode.rb`: replace `sha256 "REPLACE_WITH_SHA256"` with the printed value. Commit and push (to this repo or to your tap repo, depending on where the formula lives).

## 5. Homebrew tap (your formula repo)

If you use a tap (e.g. `homebrew-voxcode`):

1. Copy the updated `Formula/voxcode.rb` into the tap repo’s `Formula/` directory (or update it there with the new `url`, `version`, and `sha256`).
2. Commit and push the tap repo. Users run `brew update && brew upgrade voxcode`.

## 6. Optional: Homebrew core

For `brew install voxcode` without a tap, submit a PR to [Homebrew/homebrew-core](https://github.com/Homebrew/homebrew-core) with your formula (or an updated version of it). Follow [their formula submission guidelines](https://docs.brew.sh/Adding-Software-to-Homebrew).
