#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python -m pip install -q -r requirements.txt pyinstaller
pip install -q -e .

pyinstaller --onefile -n vox voxcode/main.py
mv dist/vox voxcode-macos
echo "Built: voxcode-macos"
