#!/usr/bin/env python3
"""One-line review of Earth, in the Moon's own voice."""

import os

ENTRY = "I've pulled your tides for four billion years, and your brightest species still stares up at me asking for a sign."


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    # Never change the mode of the grader's /output mount itself
    # (0777, root-owned). Only normalise the mode of an ordinary
    # output directory, and never crash if that fails.
    if os.path.abspath(outdir) != "/output":
        try:
            os.chmod(outdir, 0o755)
        except OSError:
            pass
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
