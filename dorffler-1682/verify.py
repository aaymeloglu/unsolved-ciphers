#!/usr/bin/env python3
"""Decode the frozen transcription with the surviving key and check the reading against it.

    uv run python dorffler-1682/verify.py            # exits non-zero if anything is stale
    uv run python dorffler-1682/verify.py --write    # rewrite decryption.txt and counts.json

The checks are in cipherkit/keyread.py and are the same for every reading of this kind.
"""
from pathlib import Path
from cipherkit.keyread import main

if __name__ == "__main__":
    main(Path(__file__).parent, "0db5df31312b4eb20e38278a38bb9c20d4f967fdfdf4c50240731eb129c74875")
