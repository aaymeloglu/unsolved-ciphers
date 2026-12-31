"""Ciphertext-only search for homophonic substitution, one sign to one letter.

    model = NgramModel(normalize(text("fr"), folds=EARLY_MODERN_FOLDS))
    best = solve([tokens], model)[0]        # Solution(score, key, seed), best first
    print(best.decode(tokens))

The score is the mean of log(1 + corpus count) over 5-letter windows, divided by the index of
coincidence of the decoded text. Without the division a homophonic search drifts to keys that
give almost every sign a common letter: the n-gram score of "eseneseren" is good and nothing
charges for it. The index of coincidence does. CTTS (George Lasry) scores this way.

The search is C, compiled with the system `cc` on first use and cached; it is much
faster than calling `anneal` with a Python score. `NgramModel.score` is the same score in
Python, for use with `anneal`, `climb` or a check.

What it cannot do: many syllable or word signs (see `syllabic`), nulls, a key that changes part way through, or wrong
word breaks in `runs`. Run `controls.matched_control` first, and see README.md for what it reads.
"""
from __future__ import annotations

import collections
import concurrent.futures
import ctypes
import math
import os
from collections.abc import Mapping, Sequence
from typing import NamedTuple

from ._native import library

ORDER = 5


class NgramModel:
    """5-letter counts of a normalized text without spaces. The alphabet is the text's own
    unless given; keep it small (24 letters need a 32 MB table)."""

    def __init__(self, text: str, alphabet: str | None = None):
        self.alphabet = alphabet or "".join(sorted(set(text)))
        if len(self.alphabet) > 40:
            raise ValueError(f"alphabet of {len(self.alphabet)} characters is too large for a 5-gram table")
        known = set(self.alphabet)
        if not set(text) <= known:
            raise ValueError(f"text has characters outside the alphabet: {sorted(set(text) - known)}")
        self.counts = collections.Counter(text[i : i + ORDER] for i in range(len(text) - ORDER + 1))
        self._table = None
        # What the training text scores on itself. Unseen text of the same kind scores lower;
        # `solve` sets its temperatures from this, since scores grow with the size of the corpus.
        n, n_grams = len(text), sum(self.counts.values())
        if not n_grams:
            raise ValueError("the text is empty or shorter than one window")
        ic = sum(c * c for c in collections.Counter(text).values()) / (n * n) * len(self.alphabet)
        self.self_score = 100.0 * sum(c * math.log1p(c) for c in self.counts.values()) / n_grams / ic

    def table(self) -> ctypes.Array:
        if self._table is None:
            n = len(self.alphabet)
            index = {c: i for i, c in enumerate(self.alphabet)}
            t = (ctypes.c_float * n**ORDER)()
            for gram, count in self.counts.items():
                at = 0
                for c in gram:
                    at = at * n + index[c]
                t[at] = math.log1p(count)
            self._table = t
        return self._table

    def score(self, *runs: str) -> float:
        """Score of decoded text; higher is better. Windows do not cross from one run to the next.
        Compare scores only for the same ciphertext and the same model."""
        total, n_windows = 0.0, 0
        letters: collections.Counter = collections.Counter()
        for run in runs:
            letters.update(run)
            for i in range(len(run) - ORDER + 1):
                total += math.log1p(self.counts.get(run[i : i + ORDER], 0))
                n_windows += 1
        if not n_windows:
            raise ValueError(f"no run has {ORDER} letters")
        n = sum(letters.values())
        ic = sum(c * c for c in letters.values()) / (n * n) * len(self.alphabet)
        return 100.0 * total / n_windows / ic


class Solution(NamedTuple):
    score: float
    key: dict
    seed: int

    def decode(self, tokens: Sequence) -> str:
        return "".join(self.key[t] for t in tokens)


def windows(runs: Sequence[Sequence]) -> tuple[list, list[int], list[int]]:
    """(symbols, symbol ids of every window end to end, tokens per symbol)."""
    runs = [list(r) for r in runs]
    if not any(len(r) >= ORDER for r in runs):
        raise ValueError(f"no run has {ORDER} tokens; pass a list of token lists")
    count = collections.Counter(t for r in runs for t in r)
    symbols = sorted(count, key=str)
    ids = {s: i for i, s in enumerate(symbols)}
    win = [ids[t] for r in runs for i in range(len(r) - ORDER + 1) for t in r[i : i + ORDER]]
    return symbols, win, [count[s] for s in symbols]


def solve(
    runs: Sequence[Sequence],
    model: NgramModel,
    *,
    fixed: Mapping | None = None,
    restarts: int = 64,
    sweeps: int = 200,
    t0: float | None = None,
    t1: float | None = None,
    seed: int = 0,
    workers: int | None = None,
) -> list[Solution]:
    """Every restart's best key, best score first. `runs` is a list of token lists; text on the
    two sides of a gap or a clear passage belongs in separate runs. `fixed` holds known values;
    to use clear text inside a run, give its letters as tokens of their own and fix them.

    Look at more than the first result: when the search has found the key, several restarts
    end on the same one. When they all differ, it has not.

    Temperatures default to 0.8 * model.self_score / symbols, cooling to 1/25 of that. One move
    changes the score by about that much, so a fixed temperature that suits 35 symbols and a large
    corpus is far too hot for 100 symbols or a small one, and the search then never settles.
    """
    symbols, win, count = windows(runs)
    ids = set(symbols)
    letters = {c: i for i, c in enumerate(model.alphabet)}
    fixed = {s: v for s, v in (fixed or {}).items() if s in ids}
    n = len(symbols)
    t0 = 0.8 * model.self_score / n if t0 is None else t0
    t1 = t0 / 25 if t1 is None else t1
    c_win = (ctypes.c_int * len(win))(*win)
    c_count = (ctypes.c_int * n)(*count)
    c_fixed = (ctypes.c_int * n)(*(letters[fixed[s]] if s in fixed else -1 for s in symbols))
    table, lib = model.table(), library()

    def one(r: int) -> Solution:  # ctypes drops the GIL, so threads run in parallel
        key, score = (ctypes.c_int * n)(), (ctypes.c_double * 1)()
        if lib.homophonic_solve(n, len(letters), len(win) // ORDER, c_win, table, c_count, c_fixed,
                                1, sweeps, t0, t1, seed + r, key, score):
            raise MemoryError("homophonic_solve")
        return Solution(score[0], {s: model.alphabet[key[i]] for i, s in enumerate(symbols)}, seed + r)

    with concurrent.futures.ThreadPoolExecutor(workers or max(1, (os.cpu_count() or 2) // 2)) as ex:
        return sorted(ex.map(one, range(restarts)), key=lambda s: -s.score)
