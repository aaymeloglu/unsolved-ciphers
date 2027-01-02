"""Solve each of the five other letters from its own signs alone, without the R5430 key, and compare the keys.
Needs the corpus: python -m cipherkit.corpora fetch it.  Usage: controls_letters.py [r5427 ...]"""
import random, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent))
from cipherkit import *
from cipherkit.corpora import text

key = {c[0]: c[1] for c in (l.split("\t") for l in (H / "key.tsv").read_text().splitlines()[1:])}
model = NgramModel(normalize(text("it"), folds=EARLY_MODERN_FOLDS))
for d in sys.argv[1:] or ["r5425", "r5426", "r5427", "r5428", "r5429"]:
    runs, cur = [], []
    for t in (t for l in (H / f"transcription_{d}.txt").read_text().splitlines() if l and l[0] != "#" for t in l.split()):
        if t[0] == "<" or t in ("_", "hash2"):
            runs.append(cur); cur = []
        elif t != "abbr":
            cur.append(t)
    runs = [r for r in runs + [cur] if r]
    toks = [t for r in runs for t in r]
    best = solve(runs, model, restarts=32)[0]
    one = [t for t in toks if len(key[t]) == 1]
    q = toks[:]; random.Random(1).shuffle(q)
    print(f"{d}: {len(toks)} signs, {len(set(toks))} kinds; score {best.score:.1f}, shuffled {solve([q], model, restarts=32)[0].score:.1f}; "
          f"{sum(best.key[t] == key[t] for t in one)} of {len(one)} letter signs as in key.tsv", flush=True)
