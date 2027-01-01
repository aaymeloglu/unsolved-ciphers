"""Solve the signs again from nothing, and run the controls. Needs the corpus: python -m cipherkit.corpora fetch it"""
import random, re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent))
from cipherkit import *
from cipherkit.corpora import text

key = {c[0]: c[1] for c in (l.split("\t") for l in (H / "key.tsv").read_text().splitlines()[1:])}
words = [l.split() for l in (H / "transcription_r5430.txt").read_text().splitlines() if l and not l.startswith("#")]
runs, cur = [], []
for t in (t for w in words for t in w):        # word division is not given to the solver
    if t[0] == "<" or t in ("_", "hash2"):
        runs.append(cur); cur = []
    else:
        cur.append(t)
runs = [r for r in runs + [cur] if r]
toks = [t for r in runs for t in r]
corpus = normalize(text("it"), folds=EARLY_MODERN_FOLDS)
model = NgramModel(corpus)


def share(found, rr):
    s = [(found[t], key[t]) for r in rr for t in r if len(key[t]) == 1]
    return sum(a == b for a, b in s) / len(s)


best = solve(runs, model, restarts=128)
print(f"{len(toks)} signs, {len(set(toks))} kinds; best score {best[0].score:.1f}; {share(best[0].key, runs):.1%} of letter signs have their final value")
sh = []
for s in range(5):
    q = toks[:]; random.Random(s).shuffle(q); sh.append(solve([q], model, restarts=64)[0].score)
print("same signs shuffled, best of 64 runs each:", [round(x, 1) for x in sh])
n, half, rest = 0, [], []
for r in runs:
    (half if n < len(toks) / 2 else rest).append(r); n += len(r)
for name, a, b in (("first", half, rest), ("second", rest, half)):
    k = solve(a, model, restarts=128)[0].key
    seen = [t for r in b for t in r if t in k and len(key[t]) == 1]
    print(f"key from the {name} half alone: {sum(k[t] == key[t] for t in seen)} of {len(seen)} signs right in the other half")
