#!/usr/bin/env python3
"""How short can a homophonic text be before `cipherkit.solve` stops reading it?

    uv run python tools/bench_homophonic.py fr            # needs `cipherkit.corpora fetch fr`

Trains on the first 90% of a corpus and enciphers passages from the last 10%. Prints, for each
length and number of tokens per symbol, how many of the passages came out at least 80% right,
judged on the best-scoring restart. A few minutes per language.
"""
from __future__ import annotations

import argparse
import random
import statistics

from cipherkit import EARLY_MODERN_FOLDS, NgramModel, homophonic_control, normalize, solve
from cipherkit.corpora import text


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lang")
    ap.add_argument("--lengths", type=int, nargs="+", default=[100, 150, 200, 300, 500])
    ap.add_argument("--ratios", type=int, nargs="+", default=[6, 5, 4, 3], help="tokens per symbol")
    ap.add_argument("--passages", type=int, default=8)
    ap.add_argument("--restarts", type=int, default=48)
    args = ap.parse_args()
    corpus = normalize(text(args.lang), folds=EARLY_MODERN_FOLDS)
    cut = int(len(corpus) * 0.9)
    model, held_out = NgramModel(corpus[:cut]), corpus[cut:]
    print("signs", *(f"{r} per symbol" for r in args.ratios), sep=" | ")
    for n in args.lengths:
        cells = []
        for ratio in args.ratios:
            right = []
            for seed in range(args.passages):
                start = random.Random(f"{n}/{ratio}/{seed}").randrange(len(held_out) - n)
                plain = held_out[start : start + n]
                if round(n / ratio) < len(set(plain)):
                    continue  # fewer symbols than letters
                tokens, _ = homophonic_control(plain, round(n / ratio), seed=seed)
                best = solve([tokens], model, restarts=args.restarts)[0]
                right.append(sum(a == b for a, b in zip(best.decode(tokens), plain)) / n)
            read = sum(x >= 0.8 for x in right)
            cells.append(f"{read}/{len(right)}, median {statistics.median(right):.2f}" if right else "-")
        print(n, *cells, sep=" | ", flush=True)


if __name__ == "__main__":
    main()
