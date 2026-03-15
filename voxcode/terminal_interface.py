"""Transcript review: send / edit / retry."""
from __future__ import annotations

from rich.console import Console

try:
    from prompt_toolkit import prompt as pt_prompt
except ImportError:
    pt_prompt = None


def _input_with_prefill(prompt: str, prefill: str, console: Console) -> str:
    """Read a line with pre-filled text; user can move cursor and edit."""
    if pt_prompt is not None and prefill:
        result = pt_prompt(prompt, default=prefill)
        return (result or prefill).strip()
    console.print(prefill)
    return input(prompt).strip() or prefill


class TranscriptReviewController:
    """Display final transcript and handle send / edit / retry."""

    def __init__(self, console: Console) -> None:
        self._console = console

    def run(self, transcript: str) -> str | None:
        """Return text to send, or None for retry. Caller prints transcript and hints."""
        while True:
            choice = self._console.input("> ").strip().lower()
            if choice == "" or choice == "s" or choice == "send":
                return transcript
            if choice == "e":
                prefill = transcript.replace("\n", " ").strip()
                self._console.print("Edit (change what you need, then press Enter):")
                self._console.print(prefill)
                edited = _input_with_prefill("> ", prefill, self._console)
                if edited:
                    return edited
                return transcript
            if choice == "r":
                return None
