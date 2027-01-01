#!/usr/bin/env python3
"""How much Spanish the key gives, against 60 tables of the same build with their values dealt at random.

    uv run python -m cipherkit.corpora fetch es      # once
    uv run python breisach-1634/control.py           # a few seconds

Counted: the share of letters that fall in Spanish words of five letters or more, over every unbroken run of cipher
numbers. A random table keeps the real one's rows: the numbers of one letter stay together and take another letter;
the five numbers of one syllable row stay together and take another row's five values.
"""
import collections
import random
import re
from pathlib import Path

from cipherkit import EARLY_MODERN_FOLDS, normalize
from cipherkit.corpora import text

HERE = Path(__file__).resolve().parent
TABLES = 60


def fold(s):
    return s.replace("v", "u").replace("j", "i").replace("ñ", "n")


def words():
    c = collections.Counter(normalize(text("es"), folds=EARLY_MODERN_FOLDS, keep_spaces=True).split())
    return {w for w, n in c.items() if len(w) >= 5 and n >= 3}


def score(table, runs, vocab):
    good = total = 0
    for run in runs:
        s = "".join(fold(table[x]) for x in run)
        best = [0] * (len(s) + 1)
        for j in range(1, len(s) + 1):
            best[j] = max([best[j - 1]] + [best[i] + j - i for i in range(max(0, j - 18), j - 4) if s[i:j] in vocab])
        good += best[-1]
        total += len(s)
    return good / total


def main():
    key = dict(l.split("\t") for l in (HERE / "key.tsv").read_text().splitlines()[1:])
    key = {k: v for k, v in key.items() if re.fullmatch(r"\d{1,2}:?", k)}
    runs = []
    for line in (HERE / "transcription.txt").read_text().splitlines():
        for part in re.split(r"\{[^}]*\}", line.split(" | ")[1]):
            run = []
            for t in part.split() + ["?"]:
                g = t.split("/")[0]
                if g in key:
                    run.append(g)
                elif run:
                    runs.append(run)
                    run = []
    vocab = words()
    cells = collections.defaultdict(list)
    for k, v in key.items():
        n, dot = int(k.strip(":")), ":" in k
        cells[(dot, n // 5) if dot or n >= 65 else v].append(k)
    letters = [c for c in cells if isinstance(c, str)]
    rows = [c for c in cells if not isinstance(c, str)]
    results = []
    for seed in range(TABLES):
        r = random.Random(seed)
        table = {}
        for c, v in zip(letters, r.sample(letters, len(letters))):
            table.update(dict.fromkeys(cells[c], v))
        for c, d in zip(rows, r.sample(rows, len(rows))):
            values = [key[k] for k in cells[d]]
            table.update({k: values[i % len(values)] for i, k in enumerate(cells[c])})
        results.append(score(table, runs, vocab))
    print(f"{sum(map(len, runs))} numbers in {len(runs)} runs")
    print(f"the key: {score(key, runs, vocab):.1%} of the letters in words of five letters or more")
    print(f"{TABLES} random tables: mean {sum(results) / TABLES:.1%}, highest {max(results):.1%}")


if __name__ == "__main__":
    main()
