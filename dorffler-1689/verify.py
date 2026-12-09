#!/usr/bin/env python3
"""Decode the frozen transcription with the surviving key and check the reading against it.

    uv run python dorffler-1689/verify.py            # exits non-zero if anything is stale
    uv run python dorffler-1689/verify.py --write    # rewrite decryption.txt and counts.json

The checks are in cipherkit/keyread.py and are the same for every reading of this kind.
"""
from pathlib import Path
from cipherkit.keyread import main

if __name__ == "__main__":
    main(Path(__file__).parent, "e6ab1b1bd24dac5d831785804a7f785457f49544a27dfa428774b7b464b70bbe")
