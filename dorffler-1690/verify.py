#!/usr/bin/env python3
"""Decode the frozen transcription with the surviving key and check the reading against it.

    uv run python dorffler-1690/verify.py            # exits non-zero if anything is stale
    uv run python dorffler-1690/verify.py --write    # rewrite decryption.txt and counts.json

The checks are in cipherkit/keyread.py and are the same for every reading of this kind.
"""
from pathlib import Path
from cipherkit.keyread import main

if __name__ == "__main__":
    main(Path(__file__).parent, "324c393feaed269482317406edfb203f7916cb2710e019896f7371f8399197ea")
