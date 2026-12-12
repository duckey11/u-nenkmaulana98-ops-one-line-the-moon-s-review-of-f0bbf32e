#!/usr/bin/env python3
"""Satu baris ulasan dari Bulan, disusun dari potongan kecil."""
import os
import sys

ERA = "Four billion years watching Earth"
VISIT = "then in 1969 Neil walked on my face"
GESTURE = "planted a flag"
VERDICT = "and Earth still introduces me as the help."

def assemble(parts):
    return ", ".join(parts)


def build_line():
    return assemble([ERA, VISIT, GESTURE, VERDICT])

def check(line):
    if not 1 <= len(line) <= 140:
        sys.exit(f"panjang baris tidak sah: {len(line)}")
    return line


def emit(line, folder="/output"):
    if not os.path.isdir(folder):
        os.mkdir(folder, 0o755)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    emit(check(build_line()))

# r3: satu baris tetap, komentar ini saja yang bertambah.
