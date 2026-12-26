"""Place the groups a station received in the transposition rectangle of their part.

    python3 chicherin-1919-316/solve/layout.py MODEL.bin [part]     # writes solve/layout_<part>.tsv

The column order is known (../key.json). What is not known is where the operator lost groups: each
part was longer than what he wrote down, and he did not always mark a loss. A lost group moves every
later letter five places along the transmission, so the rows stop reading from that point on.

The search is a dynamic programme over (group, number of letters lost before it). For each state it
keeps the best layout found so far. A layout is scored by the four-letter log-likelihood ratio of
the rows, read across the row ends, with cells not yet filled summed out (MODEL.bin, the table built
by Cyphersolver's model.py; see README.md here). Each loss assumed after the first group costs
COST units, so that a loss is placed only where the rows gain more than that. The same settings are
used for every part and for the controls.

Controls, written to the same files: the same groups with their letters shuffled, and the real
groups under 20 random column orders.
"""
import hashlib
import json
import random
import sys
from array import array
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
W = 27
COST = 6.0
SEARCH = (6.0, 12.0, 24.0)
UNK = 26


def load_model(path):
    raw = Path(path).read_bytes()
    a = array("f")
    a.frombytes(raw)
    if len(a) != 27 ** 4:
        raise SystemExit("MODEL.bin is not a 27x27x27x27 float32 table")
    return a.tolist(), hashlib.sha256(raw).hexdigest()


def code(ch):
    return UNK if ch in "?." else ord(ch) - 97


def fit(groups, n, key, model, offset=0, jump=COST, unit=5):
    """Best layouts of `groups` in a rectangle of n cells: [(score, gaps, grid)], best first.

    gaps[i] is the number of cells left empty before group i; gaps[-1] is what is left after the
    last group. offset (0-4) is added to the first gap, for a part whose length is not a multiple
    of five.
    """
    h = n // W
    col_of = [0] * W
    for c, block in enumerate(key):
        col_of[block] = c

    def cell(w):
        return (w % h) * W + col_of[w // h]

    def gain(grid, q, x):
        d = 0.0
        for st in range(max(0, q - 3), min(q, n - 4) + 1):
            a, b, c, e = grid[st], grid[st + 1], grid[st + 2], grid[st + 3]
            old = model[((a * 27 + b) * 27 + c) * 27 + e]
            v = [a, b, c, e]
            v[q - st] = x
            d += model[((v[0] * 27 + v[1]) * 27 + v[2]) * 27 + v[3]] - old
        return d

    received = sum(len(g) for g in groups) + offset
    states_n = (n - received) // unit + 1
    states = {}
    pos = 0
    for gi, g in enumerate(groups):
        if gi == 0:
            cand = [(s, 0.0, bytearray([UNK]) * n, [], 0) for s in range(states_n)]
        else:
            cand = [(s, sc, grid, gaps, s0)
                    for s0, (sc, grid, gaps) in states.items() for s in range(s0, states_n)]
        best = {}
        for s, sc, grid, gaps, s0 in cand:
            w0 = offset + pos + s * unit
            if w0 + len(g) > n:
                continue
            d = -jump if (gi > 0 and s > s0) else 0.0
            placed = []
            for k, ch in enumerate(g):
                x = code(ch)
                if x == UNK:
                    continue
                q = cell(w0 + k)
                d += gain(grid, q, x)
                grid[q] = x
                placed.append(q)
            for q in placed:
                grid[q] = UNK
            if s not in best or sc + d > best[s][0]:
                best[s] = (sc + d, grid, gaps, s0, w0)
        states = {}
        for s, (sc, grid, gaps, s0, w0) in best.items():
            grid = bytearray(grid)
            for k, ch in enumerate(g):
                x = code(ch)
                if x != UNK:
                    grid[cell(w0 + k)] = x
            states[s] = (sc, grid, gaps + [(s - s0) * unit if gi else offset + s * unit])
        pos += len(g)
    out = []
    for s, (sc, grid, gaps) in states.items():
        tail = n - received - s * unit
        if tail >= 0:
            out.append((sc, gaps + [tail], grid))
    out.sort(key=lambda x: -x[0])
    return out


def rows(grid):
    t = "".join("?" if x == UNK else chr(97 + x) for x in grid)
    return [t[i:i + W] for i in range(0, len(t), W)]


def raw_score(grid, model):
    n = len(grid)
    return sum(model[((grid[i] * 27 + grid[i + 1]) * 27 + grid[i + 2]) * 27 + grid[i + 3]] for i in range(n - 3))


def best_fit(groups, n, key, model):
    """The best layout the search finds: (objective, gaps, grid).

    The search keeps one layout per state, so it can miss the best one; it is therefore run with
    each penalty in SEARCH and each possible offset of the first group, and every layout found is
    judged by one objective: the row score less COST for each loss assumed after the first group."""
    offsets = [0] if n % 5 == 0 else range(5)
    best = None
    for jump in SEARCH:
        for o in offsets:
            _, gaps, grid = fit(groups, n, key, model, offset=o, jump=jump)[0]
            losses = sum(1 for x in gaps[1:-1] if x)
            obj = raw_score(grid, model) - COST * losses
            if best is None or obj > best[0]:
                best = (obj, gaps, grid)
    return best


def describe(gaps):
    return " ".join(f"{i}:{x}" for i, x in enumerate(gaps) if x)


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    model, sha = load_model(sys.argv[1])
    sys.path.insert(0, str(ROOT))
    import verify
    key = json.loads((ROOT / "key.json").read_text())
    order = key["order"]
    for part in key["parts"]:
        name, n = part["name"], part["length"]
        if len(sys.argv) == 3 and sys.argv[2] != name:
            continue
        groups = [g.lower() for g in verify.part_groups(part)]
        lines = [f"# model sha256 {sha}", f"# part {name}: {len(groups)} groups, {sum(map(len, groups))} letters of {n}",
                 "run\tscore\tgaps (group index:cells left empty before it; last index = after the last group)"]
        chosen = best_fit(groups, n, order, model)
        lines.append(f"real\t{chosen[0]:.1f}\t{describe(chosen[1])}")
        rng = random.Random(316)
        text = "".join(groups)
        for i in range(5):
            x = list(text)
            rng.shuffle(x)
            sh, p = [], 0
            for g in groups:
                sh.append("".join(x[p:p + len(g)]))
                p += len(g)
            sc, gaps, _ = best_fit(sh, n, order, model)
            lines.append(f"shuffled letters {i + 1}\t{sc:.1f}\t{describe(gaps)}")
        for i in range(20):
            k = order[:]
            rng.shuffle(k)
            sc, gaps, _ = best_fit(groups, n, k, model)
            lines.append(f"random order {i + 1}\t{sc:.1f}\t{describe(gaps)}")
        lines.append("# rows under the layout found for the real text")
        lines += [f"# {i:2d} {r}" for i, r in enumerate(rows(chosen[2]))]
        (HERE / f"layout_{name}.tsv").write_text("\n".join(lines) + "\n")
        print(name, f"{chosen[0]:.1f}", describe(chosen[1]))


if __name__ == "__main__":
    main()
