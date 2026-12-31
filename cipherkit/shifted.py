"""Exhaustive search for shifted-row tables: two-figure signs in rows, each row the alphabet in
order from its own starting letter.

Mexican military and government telegrams of about 1912-1932 use four such rows over 01-00
(`MEXICAN_ROWS`: 01-26, 27-52, 53-78, 79-00), so there are only 26**4 = 456,976 keys and all of
them can be tried in seconds, with no crib:

    model = NgramModel(normalize(text("es")), alphabet=LATIN)
    best = solve_rows([run1, run2], model)[0]      # RowKey(score, "ohqt", key)

Split the runs at clear text and at every unread sign. The idea is Craig Vander Galien's
(Cyphersolver, `targets/murguia1916/fit.cpp`).
"""
from __future__ import annotations

import ctypes
from collections.abc import Sequence
from typing import NamedTuple

from ._native import library
from .homophonic import ORDER, NgramModel, windows

MEXICAN_ROWS = [[f"{n % 100:02d}" for n in range(a, b)] for a, b in ((1, 27), (27, 53), (53, 79), (79, 101))]


class RowKey(NamedTuple):
    score: float
    starts: str
    key: dict

    def decode(self, tokens: Sequence) -> str:
        return "".join(self.key[t] for t in tokens)


def row_key(starts: str, alphabet: str, rows: Sequence[Sequence] = MEXICAN_ROWS) -> dict:
    """The whole table for given starting letters, one per row."""
    n = len(alphabet)
    return {s: alphabet[(alphabet.index(c) + i) % n] for c, row in zip(starts, rows, strict=True) for i, s in enumerate(row)}


def solve_rows(
    runs: Sequence[Sequence], model: NgramModel, *, rows: Sequence[Sequence] = MEXICAN_ROWS, top: int = 5
) -> list[RowKey]:
    """The `top` best starting letters, best first. The alphabet is the model's, in its order. A row
    with no sign in the text gets no evidence: its starts tie and the first one is reported."""
    n = len(model.alphabet)
    if n ** len(rows) > 50_000_000:
        raise ValueError(f"{n}**{len(rows)} keys are too many to try")
    symbols, win, count = windows(runs)
    where = {s: (r, i) for r, row in enumerate(rows) for i, s in enumerate(row)}
    if unknown := [s for s in symbols if s not in where]:
        raise ValueError(f"signs in no row: {unknown}")
    k = len(symbols)
    ints = ctypes.c_int * k
    starts, scores = (ctypes.c_int * (top * len(rows)))(), (ctypes.c_double * top)()
    if library().shifted_solve(
        k, len(rows), n, len(win) // ORDER, (ctypes.c_int * len(win))(*win), model.table(), ints(*count),
        ints(*(where[s][0] for s in symbols)), ints(*(where[s][1] for s in symbols)), top, starts, scores,
    ):
        raise MemoryError("shifted_solve")
    out = []
    for t in range(top):
        letters = "".join(model.alphabet[starts[t * len(rows) + r]] for r in range(len(rows)))
        out.append(RowKey(scores[t], letters, row_key(letters, model.alphabet, rows)))
    return out
