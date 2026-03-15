"""Load and expose user configuration with safe defaults."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import tomli
except ImportError:
    tomli = None


@dataclass(frozen=True)
class VoxConfiguration:
    """Immutable configuration for voxcode."""

    model_name: str
    language: str
    enable_code_vocabulary: bool

    @classmethod
    def defaults(cls) -> "VoxConfiguration":
        return cls(
            model_name="base.en",
            language="auto",
            enable_code_vocabulary=True,
        )


def _parse_config(path: Path) -> dict[str, Any]:
    if not path.exists() or not path.is_file():
        return {}
    if tomli is None:
        return {}
    try:
        with open(path, "rb") as f:
            return tomli.load(f)
    except (tomli.TOMLDecodeError, OSError):
        return {}


def load_configuration(overrides: dict[str, Any] | None = None) -> VoxConfiguration:
    """Load config from ~/.voxcode/config.toml and merge with overrides."""
    config_path = Path.home() / ".voxcode" / "config.toml"
    raw = _parse_config(config_path)
    d = VoxConfiguration.defaults()
    merged = {
        "model_name": raw.get("model_name", d.model_name),
        "language": raw.get("language", d.language),
        "enable_code_vocabulary": bool(
            raw.get("enable_code_vocabulary", d.enable_code_vocabulary)
        ),
    }
    if overrides:
        for k in ("model_name", "language", "enable_code_vocabulary"):
            if k in overrides:
                merged[k] = overrides[k] if k != "enable_code_vocabulary" else bool(overrides[k])
    return VoxConfiguration(**merged)
