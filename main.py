#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry, 1 Dec 2026.

Writes the chosen roast line to entry.txt inside the output directory
the harness provides. Fully deterministic: the line is a fixed string,
no network, no randomness, no clock — two runs produce identical bytes.
"""
import os

LINE = "ChatGPT wrote my breakup text in 3 seconds \u2014 then asked me to rate its empathy."


def pick_output_dir():
    """First writable directory wins: MAKEFUN_OUTPUT_DIR, /output, ./output."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return "./output"


def main():
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print("wrote %d chars (%d bytes) to %s" % (len(LINE), len(LINE.encode("utf-8")), path))


if __name__ == "__main__":
    main()
