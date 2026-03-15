"""Simple voice: record until stop, transcribe once, send/edit/retry, stdout = transcript.

TTY: press Enter to stop.
Piped: auto-stop after silence.

Status to stderr. Transcript only to stdout (pipe-friendly).
"""
from __future__ import annotations

import os
import signal
import sys
import threading
import time

import numpy as np
import sounddevice as sd

from voxcode.terminal_interface import TranscriptReviewController
from voxcode.transcription_engine import transcribe as engine_transcribe

SAMPLE_RATE = 16000
CHANNELS = 1
SILENCE_THRESHOLD = 0.01
SILENCE_DURATION = 2.5
MAX_RECORD_SECONDS = 120


def _eprint(*args: object, **kwargs: object) -> None:
    print(*args, file=sys.stderr, flush=True, **kwargs)


def _is_tty() -> bool:
    try:
        return os.isatty(sys.stdin.fileno())
    except Exception:
        return False


def _stdout_piped() -> bool:
    return not sys.stdout.isatty()


def _is_silent(chunk: np.ndarray) -> bool:
    return float(np.abs(chunk).mean()) < SILENCE_THRESHOLD


def record_tty() -> np.ndarray | None:
    """Record until Enter."""
    audio_frames: list[np.ndarray] = []
    recording = [True]
    stop_requested = threading.Event()

    def callback(indata: np.ndarray, _frames: int, _time: object, _status: object) -> None:
        if recording[0]:
            audio_frames.append(indata.copy())

    def wait_key() -> None:
        try:
            sys.stdin.readline()
            stop_requested.set()
        except Exception:
            stop_requested.set()

    try:
        stream = sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="float32",
            callback=callback,
            blocksize=1024,
        )
        stream.start()
        threading.Thread(target=wait_key, daemon=True).start()
        start = time.time()
        while not stop_requested.is_set():
            elapsed = time.time() - start
            _eprint(f"\r  Recording [{elapsed:.1f}s]  Enter=stop   ", end="")
            time.sleep(0.2)
        recording[0] = False
        stream.stop()
        stream.close()
    except Exception as e:
        _eprint(f"\r  Error: {e}")
        return None
    _eprint("\r" + " " * 45 + "\r")
    if not audio_frames:
        return None
    return np.concatenate(audio_frames, axis=0).flatten().astype(np.float32)


def record_silence() -> np.ndarray | None:
    """Record until SILENCE_DURATION of silence after speech."""
    audio_frames: list[np.ndarray] = []
    recording = [True]
    last_sound = [time.time()]
    had_speech = [False]

    def callback(indata: np.ndarray, _frames: int, _time: object, _status: object) -> None:
        if not recording[0]:
            return
        audio_frames.append(indata.copy())
        if not _is_silent(indata):
            last_sound[0] = time.time()
            had_speech[0] = True

    try:
        stream = sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="float32",
            callback=callback,
            blocksize=1024,
        )
        stream.start()
        start = time.time()
        while True:
            elapsed = time.time() - start
            silence_elapsed = time.time() - last_sound[0]
            _eprint(f"\r  Recording [{elapsed:.1f}s]  (stops after {SILENCE_DURATION}s silence)   ", end="")
            if had_speech[0] and silence_elapsed >= SILENCE_DURATION:
                break
            if elapsed >= MAX_RECORD_SECONDS:
                break
            time.sleep(0.2)
        recording[0] = False
        stream.stop()
        stream.close()
    except Exception as e:
        _eprint(f"\r  Error: {e}")
        return None
    _eprint("\r" + " " * 55 + "\r")
    if not audio_frames:
        return None
    return np.concatenate(audio_frames, axis=0).flatten().astype(np.float32)


def run(
    model_name: str = "base.en",
    lang: str | None = None,
    enable_code_vocabulary: bool = False,
    use_tty: bool | None = None,
) -> tuple[int, str | None]:
    """
    Record once, transcribe once, then send/edit/retry loop.
    Returns (exit_code, final_text). final_text is None on cancel/error or when --copy will handle it.
    """
    if use_tty is None:
        use_tty = _is_tty()
    pipe_mode = _stdout_piped()
    from rich.console import Console
    console = Console(file=sys.stderr, force_terminal=True) if pipe_mode else Console()
    review = TranscriptReviewController(console)

    signal.signal(signal.SIGINT, lambda s, f: sys.exit(1))

    while True:
        if use_tty:
            _eprint("\n  Voice (speak, then Enter to stop)\n")
            audio = record_tty()
        else:
            _eprint(f"\n  Voice (auto-stops after {SILENCE_DURATION}s silence)\n")
            audio = record_silence()

        if audio is None:
            _eprint()
            return (1, None)

        _eprint(f"  Recorded {audio.size / SAMPLE_RATE:.1f}s")
        _eprint("  Transcribing...")
        text = engine_transcribe(
            audio,
            sample_rate=SAMPLE_RATE,
            model_name=model_name,
            language=lang,
            enable_code_vocabulary=enable_code_vocabulary,
        )
        _eprint("\r  " + " " * 20 + "\r")
        if not text:
            _eprint("  No speech detected. Try again.")
            continue

        console.print("\nTranscript: " + text)
        console.print("[enter] send  [e] edit  [r] retry")
        to_send = review.run(text)
        if to_send is not None:
            _eprint()
            return (0, to_send)
        # retry: loop again
