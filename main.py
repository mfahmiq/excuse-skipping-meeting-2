"""Emit the funniest-excuse entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Competition: u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.

The entry is one fixed line: the funniest excuse for skipping a pointless
work meeting or Zoom call. It won a 16-candidate internal pairwise
tournament judged against the published judge brief (see TOURNAMENT.md).
No network, no file reads, no secrets. The program's only job is to deliver
that line byte-identically, after checking it still fits the competition's
one-line format.
"""

import os
import sys

ENTRY = "My microphone only works for meetings with an agenda. This one has a vibe."

MAX_CHARS = 140


def _check_not_empty(text: str) -> None:
    if not text:
        raise ValueError("entry is empty")


def _check_single_line(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def _check_length(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def _check_tight(text: str) -> None:
    """The entry must read as one tight line: no doubled spaces, and it
    must end on terminal punctuation so the punchline lands cleanly."""
    if "  " in text:
        raise ValueError("entry contains a double space")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")


def check_entry(text: str) -> str:
    """Validate the entry is a single clean line; return it unchanged."""
    _check_not_empty(text)
    _check_single_line(text)
    _check_length(text)
    _check_tight(text)
    return text


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str, entry: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Read back and confirm the file landed byte-identically; a silent
    # truncated write must fail loudly instead of printing success.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != entry:
            raise ValueError("entry.txt on disk does not match the entry")


def main() -> None:
    entry = check_entry(ENTRY)
    write_entry(output_path(), entry)
    print(entry)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
