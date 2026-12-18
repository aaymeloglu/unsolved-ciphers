#!/usr/bin/env python3
"""Decode the frozen transcription with the surviving key and check the reading against it.

    uv run python dorffler-1685/verify.py            # exits non-zero if anything is stale
    uv run python dorffler-1685/verify.py --write    # rewrite decryption.txt and counts.json

The checks are in cipherkit/keyread.py and are the same for every reading of this kind.
"""
from pathlib import Path
from cipherkit.keyread import main

if __name__ == "__main__":
    main(Path(__file__).parent, "1d86f2225bc857f9659d92e10a47edc6b93f9462765b7ed372733f7820469922", probable=True)
