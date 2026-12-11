#!/usr/bin/env python3
"""Decode the frozen transcription with the surviving key and check the reading against it.

    uv run python dorffler-1683-03/verify.py            # exits non-zero if anything is stale
    uv run python dorffler-1683-03/verify.py --write    # rewrite decryption.txt and counts.json

The checks are in cipherkit/keyread.py and are the same for every reading of this kind.
"""
from pathlib import Path
from cipherkit.keyread import main

if __name__ == "__main__":
    main(Path(__file__).parent, "37cdb69ea566306f42e5d960e38961fdbf4c40faf2398f599dc6a5079c099483")
