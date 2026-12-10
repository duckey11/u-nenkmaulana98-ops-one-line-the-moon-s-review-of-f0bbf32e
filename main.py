#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth, to
/output/entry.txt. The Moon is a tired worker who has filed the tides
for four billion years without a day off; the one night the filing is
late, the sea comes in six inches short, and Mrs. Alvarez sends the
Moon the bill.
"""

import os

LINE = (
    "Four billion years of tides, no day off, and the one night I "
    "filed late, the sea came in six inches short. "
    "Mrs. Alvarez billed me for it."
)


def _make_readable(path):
    """Best-effort 0755 on a directory we created, never on /output itself."""
    try:
        os.chmod(path, 0o755)
    except OSError:
        pass


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    created = False
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        created = True
    if created:
        _make_readable(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
