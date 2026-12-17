#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line - make.fun entry.

Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR (default
/output). The text is checked against the competition gate before
anything is written, so a bad text fails loudly instead of leaving
a bad file behind a success exit code. Standard library only.
"""
import os
import sys
from pathlib import Path

TEXT = 'By 2030, your fridge will order milk, judge your leftovers, and still pretend it has never seen that cake.'
MAX_CHARS = 160
MAX_WORDS = None
OUT_NAME = "entry.txt"  # handwritten dec17


def gate_error(text):
    """Return an error message if text fails the gate, else None."""
    if not text.strip():
        return "gate: text is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return f"gate: text is {len(text)} characters, over the {MAX_CHARS} limit"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return f"gate: text is {len(text.split())} words, over the {MAX_WORDS} limit"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"gate: text is not valid UTF-8: {exc}"
    return None


def write_entry(text, out_dir):
    """Write text plus a trailing newline, then verify the bytes."""
    path = Path(out_dir) / OUT_NAME
    tmp_path = path.with_suffix(".txt.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path.write_bytes((text + "\n").encode("utf-8"))
        tmp_path.chmod(0o644)
        tmp_path.replace(path)
    except OSError as exc:
        print(f"error: could not write {path}: {exc}", file=sys.stderr)
        try:
            tmp_path.unlink()
        except OSError:
            pass
        return 1
    if path.read_bytes() != (text + "\n").encode("utf-8"):
        print(f"error: wrote {path} but contents do not match", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


def main():
    error = gate_error(TEXT)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    return write_entry(TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    raise SystemExit(main())
