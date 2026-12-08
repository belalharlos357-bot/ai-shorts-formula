#!/usr/bin/env python3
"""Best AI Shorts Formula entry program.

Writes the final AI Shorts formula text to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Standard library only.
Competition: u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space.

The formula packs the judge brief's five elements into 279 characters:
H = hook lock (opening frame, first line, open loop), C = caption
system (word-by-word, font, placement, highlight rule and why),
R = retention beat grid applied to the example Short (06:00 alarm,
02:00/03:30/05:00 agent moves, the break, the reveal), T = tool
chain with exact settings, S = how the three locks carry into the
next Short of the series.
"""

import os
import sys

ENTRY_TEXT = (
    "H0-2:6:00 alarm,blur wallet;'farmed as I slept-1 broke'loop:balance?"
    "C:word-by-word sans lowcenter;nums yellow=stakes."
    "R2/8/14/20/25/30:2:00 claim|3:30 stake=rehook|5:00 compound|"
    "break:gasx2|reveal+Q>alarm."
    "T:Seedance9:16,11Labs1.05x,Whisper>CapCut,1080x1920."
    "S:lock3;swap nums+break"
)

MIN_CHARS = 1
MAX_CHARS = 280


def gate_errors(text):
    """Return a list of gate violations for text; empty list means valid.

    Beyond the published gate (UTF-8, 1-280 characters, not only white
    space) this also rejects non-ASCII text and line breaks. The sealed
    scorer's counting method is not published, so the entry is kept
    pure ASCII on one line: character count, byte count and code-point
    count then agree under every counting method, and no future edit
    can silently break that invariant.
    """
    errors = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("text is not encodable as UTF-8")
    if not text.isascii():
        errors.append("text is not pure ASCII (char/byte counts would diverge)")
    if "\n" in text or "\r" in text:
        errors.append("text spans more than one line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        errors.append(
            "character count %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        errors.append("text is blank or whitespace only")
    return errors


def write_entry(target, text):
    """Write text to target as UTF-8 bytes with mode 0644."""
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = text.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)


def output_dir():
    """Resolve the output directory.

    MAKEFUN_OUTPUT_DIR wins when set (the scoring harness points it at
    the writable output mount). Otherwise fall back to /output, the
    path the competition gate reads. The module directory is never
    used for output: the scoring sandbox mounts the program read-only.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def entry_path():
    """Absolute path of the entry file inside the output directory."""
    return os.path.join(output_dir(), "entry.txt")


def main():
    target = entry_path()
    problems = gate_errors(ENTRY_TEXT)
    write_entry(target, ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("gate check failed: " + problem, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
