"""Checks on the placing of the fourth continuation.

    python3 chicherin-1919-316/solve/fourth.py MODEL.bin     # writes solve/fourth.txt

The placing in ../layout.tsv, ../edits.tsv and ../second.tsv was not found by layout.py. It was
worked out from the lines themselves, with the printed appeal as a guide for the last fifteen
(../README.md). This script measures it with the same four-letter table layout.py uses, against the
placing layout.py found and against every near alternative:

- the score of the lines under each placing;
- layout.py's search run again on the groups without the two left out as false starts;
- each other group of the same stretch left out in place of nejie, and of oafok;
- station 9's two groups at every other place in the gap they fall in, and 200 shuffles of their
  ten letters at the best place for each;
- the three groups of the sender's correction at every place in the gaps, and 200 shuffles.
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
import layout  # noqa: E402
import verify  # noqa: E402

W, H, N = 27, 35, 945


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    model, sha = layout.load_model(sys.argv[1])
    key = json.loads((ROOT / "key.json").read_text())
    order = key["order"]
    part = next(p for p in key["parts"] if p["name"] == "fourth")
    col_of = {block: c for c, block in enumerate(order)}
    frozen = verify.frozen_lines()
    all_groups = [reads[0] for line in part["lines"] for reads in frozen[line]]
    surplus = [i for i, g in enumerate(verify.part_groups(part)) if not g]
    gaps = {int(r["before_group"]): int(r["cells"]) // 5 for r in verify.tsv("layout.tsv") if r["part"] == "fourth"}
    second = {int(r["cell"]) // 5: frozen[r["line"]][int(r["group"]) - 1][0]
              for r in verify.tsv("second.tsv") if r["part"] == "fourth"}

    def slots(left_out, gaps=gaps):
        """{slot: group} for station 16's groups, 189 slots of five letters."""
        out, s = {}, 0
        for i, g in enumerate(all_groups):
            s += gaps.get(i, 0)
            if i in left_out:
                continue
            out[s] = g
            s += 1
        return out

    def score(sl):
        grid = [layout.UNK] * N
        for s, g in sl.items():
            c = col_of[s // 7]
            for k, ch in enumerate(g):
                grid[((s % 7) * 5 + k) * W + c] = layout.code(ch)
        return layout.raw_score(grid, model)

    out = [f"# model sha256 {sha}", "# scores are sums of four-letter log-likelihood ratios over the lines; higher reads more like Russian", ""]
    base = slots(surplus)
    s_base = score(base)
    s_pair = score({**base, **second})
    old = {int(a): int(b) // 5 for a, b in
           (t.split(":") for t in next(l for l in (HERE / "layout_fourth.tsv").read_text().splitlines()
                                       if l.startswith("real")).split("\t")[2].split())}
    out += ["placing\tscore of the lines\tlosses after the first group\tscore less 6 a loss",
            f"layout.py on all 143 groups (layout_fourth.tsv)\t{score(slots([], old)):.1f}\t{len(old) - 1}\t{score(slots([], old)) - 6 * (len(old) - 1):.1f}"]
    groups = [g for i, g in enumerate(all_groups) if i not in surplus]
    obj, g2, grid = layout.best_fit(groups, N, order, model)
    out.append(f"layout.py on the 141 groups without nejie and oafok: {layout.describe(g2)}\t{layout.raw_score(grid, model):.1f}\t"
               f"{sum(1 for x in g2[1:-1] if x)}\t{obj:.1f}")
    out += [f"layout.tsv, station 16 alone\t{s_base:.1f}\t{len(gaps) - 1}\t{s_base - 6 * (len(gaps) - 1):.1f}",
            f"layout.tsv with station 9's two groups (second.tsv)\t{s_pair:.1f}\t\t", ""]

    # another group left out in place of each surplus one; the groups between shift by one slot
    first_after_gap = max(i for i in gaps if i < len(all_groups))
    for d0, stretch in ((surplus[0], range(first_after_gap, surplus[1])), (surplus[1], range(surplus[1], len(all_groups)))):
        rest = [x for x in surplus if x != d0]
        res = sorted(((score({**slots(rest + [d]), **second}) - s_pair, all_groups[d]) for d in stretch), reverse=True)
        out.append(f"left out in place of {all_groups[d0]} (change in score, best first): "
                   + ", ".join(f"{g} {v:+.1f}" for v, g in res[:6]) + f"; the worst of the {len(res)} is {res[-1][0]:+.1f}")
    out.append("")

    free = [s for s in range(N // 5) if s not in base]
    rng = random.Random(316)

    def scan(groups, room, start):
        best = {}
        for s in room:
            if all(s + k in room for k in range(len(groups))):
                best[s] = score({**start, **{s + k: g for k, g in enumerate(groups)}}) - score(start)
        return best

    def shuffles(groups, room, start, n=200):
        got = []
        for _ in range(n):
            x = list("".join(groups))
            rng.shuffle(x)
            sh = ["".join(x[i:i + 5]) for i in range(0, len(x), 5)]
            got.append(max(scan(sh, room, start).values()))
        got.sort()
        return got

    pair = [second[s] for s in sorted(second)]
    room = [s for s in free if min(second) - 20 < s <= max(second)]
    res = scan(pair, room, base)
    sh = shuffles(pair, room, base)
    top = sorted(res.items(), key=lambda x: -x[1])
    out += [f"station 9's {' '.join(pair)} in the gap of 16 groups, gain by slot of the first: "
            + ", ".join(f"{s} {v:+.1f}" for s, v in top[:3]) + f" (second.tsv puts it at slot {min(second)})",
            f"  200 shuffles of the ten letters, best place for each: median {sh[100]:+.1f}, 95th {sh[190]:+.1f}, highest {sh[-1]:+.1f}", ""]

    corr = ["iujgt", "eeihe", "grsvo"]
    start = {**base, **second}
    room = [s for s in free if s not in second]
    res = scan(corr, room, start)
    sh = shuffles(corr, room, start)
    top = sorted(res.items(), key=lambda x: -x[1])
    out += [f"the correction's {' '.join(corr)} at each of {len(res)} places in the gaps, gain: "
            + ", ".join(f"slot {s} {v:+.1f}" for s, v in top[:3]),
            f"  200 shuffles of the fifteen letters, best place for each: median {sh[100]:+.1f}, 95th {sh[190]:+.1f}, highest {sh[-1]:+.1f}"]
    (HERE / "fourth.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
