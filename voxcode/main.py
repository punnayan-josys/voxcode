"""Simple voice: record → transcribe once → send/edit/retry → stdout."""
from __future__ import annotations

import sys

from voxcode.cli import config_overrides_from_args, parse_args
from voxcode.configuration import load_configuration
from voxcode.simple_voice import run as simple_run


def main() -> None:
    if "--help" in sys.argv or "-h" in sys.argv:
        from voxcode.cli import _parser
        _parser().print_help(sys.stdout)
        sys.stdout.flush()
        sys.exit(0)
    args = parse_args()
    config = load_configuration(config_overrides_from_args(args))
    # Enter to stop when stdin is a TTY (including vox | claude); silence auto-stop only when no keyboard
    code, text = simple_run(
        model_name=config.model_name,
        lang=config.language if config.language != "auto" else None,
        enable_code_vocabulary=config.enable_code_vocabulary,
        use_tty=None,
    )
    if code != 0 or text is None:
        sys.exit(1)
    if getattr(args, "copy", False):
        try:
            import pyperclip
            pyperclip.copy(text)
        except Exception:
            pass
    else:
        print(text, flush=True)
    sys.exit(0)
