"""CLI argument parsing for voxcode."""
from __future__ import annotations

import argparse
from typing import Any


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vox",
        description="Local streaming voice transcription. Pipe-friendly.",
    )
    parser.add_argument(
        "--lang",
        dest="language",
        default=None,
        metavar="CODE",
        help="Language code (e.g. en, ja). Default: auto-detect",
    )
    parser.add_argument(
        "--copy",
        action="store_true",
        help="Copy transcript to clipboard instead of stdout",
    )
    parser.add_argument(
        "--model",
        dest="model_name",
        default=None,
        metavar="NAME",
        help="Whisper model name (default from config)",
    )
    parser.add_argument(
        "--code",
        dest="enable_code_vocabulary",
        action="store_true",
        default=None,
        help="Enable code-aware speech (developer vocabulary)",
    )
    parser.add_argument(
        "--code-mode",
        dest="enable_code_vocabulary",
        action="store_true",
        default=None,
        help="Alias for --code",
    )
    parser.add_argument(
        "--no-code-mode",
        dest="enable_code_vocabulary",
        action="store_false",
        default=None,
        help="Disable code vocabulary hint",
    )
    return parser


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    return _parser().parse_args(argv)


def config_overrides_from_args(args: argparse.Namespace) -> dict[str, Any]:
    """Build config overrides from parsed args (only set non-None)."""
    overrides: dict[str, Any] = {}
    if args.language is not None:
        overrides["language"] = args.language
    if args.model_name is not None:
        overrides["model_name"] = args.model_name
    if args.enable_code_vocabulary is not None:
        overrides["enable_code_vocabulary"] = args.enable_code_vocabulary
    return overrides
