"""Ciphertext-only search for ciphers whose signs stand for letters and syllables.

    plain = normalize(text("fr"), folds=EARLY_MODERN_FOLDS, keep_spaces=True)
    model = SyllableModel(plain, syllables(plain, ("CV",)))
    best = solve_syllabic([tokens], model)[0]      # Solution(score, key, seed), best first
    print("-".join(best.key[t] for t in tokens))

The method is that of Lasry, Waldispuhl and Megyesi, "Deciphering Historical Syllabic Ciphers"
(HistoCrypt 2024): cut the corpus into the units the cipher is thought to have, count runs of four
units, and swap the values of signs by simulated annealing. The score is that of `homophonic`,
over units instead of letters.

It needs guesses that the ciphertext does not give: the language, the kinds of syllable, how words
were cut into them, and roughly how many signs each unit has. Run a control made with the same
guesses first.
"""
from __future__ import annotations

import collections
import concurrent.futures
import ctypes
import math
import os
import random
import re
from collections.abc import Iterable, Mapping, Sequence

from ._native import library
from .homophonic import Solution

ORDER = 4
VOWELS = "aeiouy"
SCHEMES = ("longest", "random")


def syllables(text: str, kinds: Iterable[str] = ("CV",), top: int | None = None) -> list[str]:
    """Syllables of the given shapes ("CV", "VC", "CCV", "CVC") in a normalized text with spaces,
    most frequent first. "qu" counts as one consonant and "u" as either."""
    con, vow = "(?:qu|[bcdfghklmnpqrstuvwxz])", f"[{VOWELS}]"
    found: collections.Counter = collections.Counter()
    for kind in kinds:
        pattern = "(?=(" + "".join(con if k == "C" else vow for k in kind) + "))"
        found.update(re.findall(pattern, text))
    return [s for s, _ in found.most_common(top)]


def cut(text: str, units: Iterable[str], scheme: str = "longest", across: bool = False, seed: int = 0) -> list[str]:
    """Cut a normalized text with spaces into units. "longest" takes the longest unit that fits;
    "random" takes any unit that fits, each equally likely. With `across` a unit may span two words."""
    if scheme not in SCHEMES:
        raise ValueError(f"scheme is one of {SCHEMES}")
    units = set(units) | (set(text) - {" "})
    if across:
        text = text.replace(" ", "")
    if scheme == "longest":
        return re.findall("|".join(sorted(map(re.escape, units), key=len, reverse=True)), text)
    fits: dict[str, list[str]] = {}
    longest, rnd, out, i = max(map(len, units)), random.Random(seed).random, [], 0
    while i < len(text):
        ahead = text[i : i + longest]
        if ahead not in fits:
            fits[ahead] = [ahead[:n] for n in range(1, len(ahead) + 1) if ahead[:n] in units]
        options = fits[ahead]
        if options:
            pick = options[int(rnd() * len(options))]
            out.append(pick)
            i += len(pick)
        else:
            i += 1  # a space
    return out


class SyllableModel:
    """Counts of runs of four units. `text` is normalized with keep_spaces=True. Memory is the
    fourth power of the number of units: 100 units take 100 MB, 150 take 500 MB."""

    def __init__(self, text: str, syllables: Iterable[str], scheme: str = "longest", across: bool = False,
                 passes: int | None = None):
        passes = passes or (3 if scheme == "random" else 1)
        parts = [cut(text, syllables, scheme, across, seed) for seed in range(passes)]
        self.counts = collections.Counter(u for part in parts for u in part)
        self.units = [u for u, _ in self.counts.most_common()]
        n = len(self.units)
        if n > 170:
            raise ValueError(f"{n} units need a table of {n**ORDER / 1e9:.1f} GB; keep the most frequent syllables")
        index = {u: i for i, u in enumerate(self.units)}
        ids = [i for part in parts for i in [*(index[u] for u in part), -1]]
        c_ids = (ctypes.c_int * len(ids))(*ids)
        self.table = (ctypes.c_uint8 * n**ORDER)()
        if library().unit_table(n, len(ids), c_ids, 1.0 / passes, self.table):
            raise MemoryError("unit_table")
        self.scheme, self.across = scheme, across
        step = max(1, len(ids) // 200_000)
        self.self_score = self._score([ids[i : i + ORDER] for i in range(0, len(ids) - ORDER, step)
                                       if min(ids[i : i + ORDER]) >= 0], self.counts)

    def _score(self, windows: Sequence[Sequence[int]], counts: Mapping) -> float:
        n, total, seen = len(self.units), 0, sum(counts.values())
        for a, b, c, d in windows:
            total += self.table[((a * n + b) * n + c) * n + d]
        return 5.0 * total / len(windows) / (sum(c * c for c in counts.values()) / seen**2 * n)

    def score(self, *runs: Sequence[str]) -> float:
        """Score of text cut into units, as `solve_syllabic` gives it."""
        index = {u: i for i, u in enumerate(self.units)}
        ids = [[index[u] for u in run] for run in runs]
        return self._score([r[i : i + ORDER] for r in ids for i in range(len(r) - ORDER + 1)],
                           collections.Counter(u for r in ids for u in r))

    def share(self, n_signs: int, caps: Mapping[str, int] | None = None) -> list[str]:
        """Give `n_signs` signs to units, each next one to the unit with the most text per sign.
        `caps` limits the signs of a unit; its keys are units, or "vowel", "consonant", "syllable".
        The rarest units may get none."""
        def cap(u: str) -> float:
            kind = "syllable" if len(u) > 1 else "vowel" if u in VOWELS else "consonant"
            return (caps or {}).get(u, (caps or {}).get(kind, math.inf))

        given = collections.Counter()
        for _ in range(n_signs):
            open_units = [u for u in self.units if given[u] < cap(u)] or self.units
            given[max(open_units, key=lambda u: self.counts[u] / (given[u] + 1))] += 1
        return list(given.elements())


def solve_syllabic(
    runs: Sequence[Sequence],
    model: SyllableModel,
    *,
    values: Sequence[str] | None = None,
    reassign: int = 0,
    fixed: Mapping | None = None,
    restarts: int = 16,
    sweeps: int = 100,
    t0: float | None = None,
    t1: float | None = None,
    seed: int = 0,
    workers: int | None = None,
) -> list[Solution]:
    """Every restart's best key, best score first. `values` lists one unit per free sign, from
    `model.share` by default; the search only swaps them. In the last `reassign` sweeps a
    sign may also take any other unit."""
    runs = [list(r) for r in runs]
    count = collections.Counter(t for r in runs for t in r)
    symbols = sorted(count, key=str)
    n = len(symbols)
    ids, index = {s: i for i, s in enumerate(symbols)}, {u: i for i, u in enumerate(model.units)}
    win = [ids[t] for r in runs for i in range(len(r) - ORDER + 1) for t in r[i : i + ORDER]]
    if not win:
        raise ValueError(f"no run has {ORDER} tokens; pass a list of token lists")
    fixed = {s: v for s, v in (fixed or {}).items() if s in ids}
    free = [s for s in symbols if s not in fixed]
    values = list(values) if values is not None else model.share(len(free))
    if len(values) != len(free):
        raise ValueError(f"{len(values)} values for {len(free)} free signs")
    given = {**fixed, **dict(zip(free, values, strict=True))}
    t0 = 0.8 * model.self_score / n if t0 is None else t0
    t1 = t0 / 25 if t1 is None else t1
    c_win, c_count = (ctypes.c_int * len(win))(*win), (ctypes.c_int * n)(*(count[s] for s in symbols))
    c_fixed = (ctypes.c_int * n)(*(index[fixed[s]] if s in fixed else -1 for s in symbols))
    c_start = (ctypes.c_int * n)(*(index[given[s]] for s in symbols))
    lib = library()

    def one(r: int) -> Solution:  # ctypes drops the GIL, so threads run in parallel
        key, score = (ctypes.c_int * n)(), (ctypes.c_double * 1)()
        if lib.syllabic_solve(n, len(model.units), len(win) // ORDER, c_win, model.table, c_count, c_fixed,
                              c_start, reassign, sweeps, t0, t1, seed + r, key, score):
            raise MemoryError("syllabic_solve")
        return Solution(score[0], {s: model.units[key[i]] for i, s in enumerate(symbols)}, seed + r)

    with concurrent.futures.ThreadPoolExecutor(workers or max(1, (os.cpu_count() or 2) // 2)) as ex:
        return sorted(ex.map(one, range(restarts)), key=lambda s: -s.score)
