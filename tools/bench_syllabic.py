#!/usr/bin/env python3
"""Does `cipherkit.solve_syllabic` read a real syllabic cipher from its signs alone?

    uv run python tools/bench_syllabic.py                 # needs `cipherkit.corpora fetch es`

Takes Pedro de Mendoza's letters of 1580 (mendoza-1580/), whose key is known, and gives the solver
only the signs. A raised mark that adds a final consonant counts as a sign of its own; --whole
keeps it on its sign, which doubles the number of different signs and defeats the solver.
Prints the share of signs given exactly the value of the published key, and the score against the
same signs shuffled. About a minute.
"""
from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path

from cipherkit import EARLY_MODERN_FOLDS, SyllableModel, normalize, solve_syllabic, syllables
from cipherkit.corpora import text

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mendoza-1581"))
import decode  # noqa: E402


def plain(value: str) -> str:
    return value.translate(str.maketrans("vjçñ", "uicn"))


def letters(whole: bool) -> list[list[tuple[str, str]]]:
    """(sign, value) for each letter; signs the key cancels are left out, unknown ones are '?'."""
    key = decode.load_key("key.tsv", "key-additions.tsv", ROOT / "mendoza-1582" / "key-additions.tsv")
    out = []
    for path in sorted((ROOT / "mendoza-1580").glob("1413-*/transcription.txt")):
        run = []
        for line in path.read_text(encoding="utf-8").splitlines():
            for sign in line.split("\t")[1].split() if "\t" in line and line[0] != "#" else []:
                value, m = decode.value(sign, key), decode.SIGN.match(sign)
                if value == "":
                    continue
                if whole or not value or not m or sign in key["code"] or sign[-1] == "&":
                    run.append((sign, plain(value or "?")))
                    continue
                base, vowel, above, under = m.groups()
                raised = [x for x in above.replace("~v", "v") if x != ":"]
                body = f"{base}/{under}/{vowel or ''}{':' if ':' in above else ''}"
                run.append((body, plain(value)[: len(value) - len(raised)]))
                run += [("^" + x, plain(key["sup"][x])) for x in raised]
        out.append(run)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--whole", action="store_true", help="keep raised consonants on their signs")
    ap.add_argument("--lengths", type=int, nargs="+", default=[1450, 2900])
    ap.add_argument("--corpora", default=str(ROOT / "corpora"))
    args = ap.parse_args()
    corpus = normalize(text("es", args.corpora), folds=EARLY_MODERN_FOLDS, keep_spaces=True)
    model = SyllableModel(corpus, syllables(corpus, ("CV",), 70))
    runs = letters(args.whole)
    for first in (0, 8, 16):
        for n in args.lengths:
            taken, left = [], n
            for run in runs[first:]:
                taken.append(run[:left])
                left -= len(taken[-1])
            signs = [[s for s, _ in run] for run in taken if run]
            flat = [pair for run in taken for pair in run]
            order = [s for s, _ in flat]
            random.Random(1).shuffle(order)
            best = solve_syllabic(signs, model, reassign=8, restarts=32, sweeps=60)[0]
            null = solve_syllabic([order], model, reassign=8, restarts=8, sweeps=60)[0]
            right = sum(best.key[s] == v for s, v in flat) / len(flat)
            print(f"from letter {first + 1}: {len(flat)} signs, {len(set(order))} different, "
                  f"{right:.0%} right, {best.score / null.score:.1f} times shuffled", flush=True)


if __name__ == "__main__":
    main()
