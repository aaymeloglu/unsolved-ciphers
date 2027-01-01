#!/usr/bin/env python3
"""Decode the frozen transcription with key.tsv and check words.txt against it.

    uv run python breisach-1634/verify.py            # exits non-zero if anything is stale
    uv run python breisach-1634/verify.py --write    # rewrite decryption.txt and counts.json
"""
from pathlib import Path

from cipherkit.keyread import main

if __name__ == "__main__":
    main(Path(__file__).resolve().parent, "26c4767bc0155bd7f7f3c16cfa1fc7bcf717317359b07d45a734151a5d392156", probable=True)
