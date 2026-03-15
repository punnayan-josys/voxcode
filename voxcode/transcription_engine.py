"""One-shot transcription with faster-whisper and optional code vocabulary."""
from __future__ import annotations

import warnings

import numpy as np


class DeveloperVocabularyProvider:
    """Vocabulary hints for Whisper to improve developer-term recognition."""

    _TERMS = (
        "Python Golang TypeScript Rust Redis PostgreSQL MongoDB Kubernetes "
        "Docker Temporal React NextJS Tailwind GraphQL CLI REST API JSON YAML "
        "protobuf gRPC LRU cache mutex goroutine async await"
    )

    @classmethod
    def get_prompt(cls) -> str:
        return cls._TERMS


def transcribe(
    waveform: np.ndarray,
    sample_rate: int,
    model_name: str = "base.en",
    language: str | None = None,
    enable_code_vocabulary: bool = False,
) -> str:
    """Transcribe audio once. Returns empty string if nothing to transcribe."""
    if waveform.size < sample_rate // 4:
        return ""
    from faster_whisper import WhisperModel

    initial_prompt = DeveloperVocabularyProvider.get_prompt() if enable_code_vocabulary else None
    lang = None if (language == "auto" or not language) else language
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        model = WhisperModel(model_name, device="cpu", compute_type="int8")
        segments, _ = model.transcribe(
            waveform.astype(np.float32),
            language=lang,
            initial_prompt=initial_prompt,
            vad_filter=True,
        )
        parts = [s.text.strip() for s in segments if s.text and s.text.strip()]
    return " ".join(parts) if parts else ""
