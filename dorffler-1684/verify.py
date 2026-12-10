#!/usr/bin/env python3
"""Decode the frozen transcription with the surviving key and check the reading against it.

    uv run python dorffler-1684/verify.py            # exits non-zero if anything is stale
    uv run python dorffler-1684/verify.py --write    # rewrite decryption.txt and counts.json

The checks are in cipherkit/keyread.py and are the same for every reading of this kind.
"""
from pathlib import Path
from cipherkit.keyread import main

if __name__ == "__main__":
    main(Path(__file__).parent, "89c6cdaa3dac4ab7e88d7776da1e2a138d87dffeaeb10da94ff5dc7b87bc75e9")
