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
    "8924": "78fa21e3f20a42684bd3aa0c509c6d411da3175a7b649f46e77b1ee3861f084f",
    "8925": "b92898cbbf06b583daf2790dbde06747fd3394039ffa63ca736392c72e760505",
    "8926": "1f22ad6c4a09f66332699baa0571f5abad6bd84863609966e3db2783a48247b3",
    "8927": "31d10405330572cd2a9a0a3d102b84bc9310bf4897fa5def1b3a33f7ed8f28b6",
    "8928": "3b8149ac08339f45ea24ffb85db56860d1e43f7498f327021e14fd81cee1facd",
    "8929": "f047b79e38a74aecfbb3c56d8ee2c80eb0282342634699d0427044ac92b0de34",
    "8930": "f4122c0f2315a21d6cfac8a5d7f2eae53406cf9c59b0b400b3bc1e77b32f7000",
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
