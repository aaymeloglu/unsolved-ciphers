#!/usr/bin/env python3
"""Decode all 7 frozen Nassau-Ewsum transcriptions with the KHA A23-311 key and check every reading.

    uv run python nassau-ewsum-1593/verify.py            # exits non-zero if anything is stale
    uv run python nassau-ewsum-1593/verify.py --write    # rewrite decryption.txt, counts.json, summary.json

All mechanical checks run through cipherkit.keyread.check(..., probable=True).
"""
import json
import sys
from pathlib import Path

from cipherkit.keyread import Stale, check

HERE = Path(__file__).resolve().parent
FROZEN_SHA = {
    "8924": "8afe914a2a2292fd77db13c162d9886daa9c7764c2934d8a2387aa0c6865fe5f",
    "8925": "db7bde5f5a01bf4bcde60450cf67c3e5fa5e1dc127eb3d5b2a8f1a6bb0a0f873",
    "8926": "375a82c4377d921932a222e0b388b52adc054e105f161aa53e96bdc8f89578f1",
    "8927": "43d2be29cca8aa1eabfefbdf086635a01f62971a8eee9d8dc0898168c944ff70",
    "8928": "0b387d31808e66ed0290ab53624904544b2970581368f4f20b4d4d76ac1e0b12",
    "8929": "f56d0ab6f669dcb9824dfc80e7fc88e02610507b5dc01607e69651d70814ea5b",
    "8930": "adf8eedf4a406b7f511464f7e180b09b1c9bde5b4867dffa361e220b875cd501",
}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    write = "--write" in argv
    summary = {}
    tot_words = tot_holes = tot_prob = tot_groups = 0
    for cid, sha in FROZEN_SHA.items():
        ldir = HERE / "letters" / cid
        try:
            dec_text, counts = check(ldir, sha, probable=True)
        except Stale as e:
            sys.exit(f"{cid}: {e}")
        cj = json.dumps(counts, indent=1) + "\n"
        if write:
            (ldir / "decryption.txt").write_text(dec_text)
            (ldir / "counts.json").write_text(cj)
        else:
            if not (ldir / "decryption.txt").exists() or (ldir / "decryption.txt").read_text() != dec_text:
                sys.exit(f"{cid}: decryption.txt is stale; run with --write")
            if not (ldir / "counts.json").exists() or (ldir / "counts.json").read_text() != cj:
                sys.exit(f"{cid}: counts.json is stale; run with --write")
        summary[cid] = counts
        tot_words += counts["cipher_words"]
        tot_holes += counts["holes"]
        tot_prob += counts["words_read_only_with_a_second_reading"]
        tot_groups += counts["groups"]

    agg = {
        "letters": summary,
        "totals": {
            "groups": tot_groups,
            "cipher_words": tot_words,
            "holes": tot_holes,
            "read_strict": tot_words - tot_holes,
            "read_share_strict": round((tot_words - tot_holes) / tot_words, 3),
            "words_read_only_with_a_second_reading": tot_prob,
            "read_with_second_readings": tot_words - tot_holes + tot_prob,
            "read_share_with_second_readings": round((tot_words - tot_holes + tot_prob) / tot_words, 3),
        },
    }
    sj = json.dumps(agg, indent=2) + "\n"
    if write:
        (HERE / "summary.json").write_text(sj)
    elif not (HERE / "summary.json").exists() or (HERE / "summary.json").read_text() != sj:
        sys.exit("summary.json is stale; run with --write")
    print(f"OK: 7 letters verified ({tot_groups} signs, {tot_words} cipher words, "
          f"{tot_words - tot_holes}/{tot_words} = {100*(tot_words - tot_holes)/tot_words:.1f}% strict, "
          f"{tot_words - tot_holes + tot_prob}/{tot_words} = {100*(tot_words - tot_holes + tot_prob)/tot_words:.1f}% with blind alts)")
    for cid, c in summary.items():
        r = c["cipher_words"] - c["holes"]
        rp = r + c["words_read_only_with_a_second_reading"]
        print(f"  {cid}: {r:3d}/{c['cipher_words']:3d} ({100*r/c['cipher_words']:5.1f}%) strict | "
              f"{rp:3d}/{c['cipher_words']:3d} ({100*rp/c['cipher_words']:5.1f}%) with alts | "
              f"holes={c['holes']} (prob={c['words_read_only_with_a_second_reading']})")


if __name__ == "__main__":
    main()
