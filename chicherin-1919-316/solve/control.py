"""Control for the layout search: a part of the 17 December cable, damaged the way the last part is.

    python3 chicherin-1919-316/solve/control.py MODEL.bin DECRYPTION.txt

DECRYPTION.txt is `targets/chicherin1919caw6241/decryption.txt` of dbourdeau/cyphersolver (commit
0a406664bc, 13 Dec 2026): three rectangles of 27 x 25 letters. The second is complete. It is
enciphered again with the column order in ../key.json, cut into groups of five, and then damaged:
the first 170 letters are removed, one group further on is dropped without a mark, and the last
three letters are removed. One letter in twelve is then replaced by a random letter. The search is
run on the result, and on the same groups with their letters shuffled. Written to control.tsv.
"""
import json
import random
import sys
from pathlib import Path

import layout

HERE = Path(__file__).resolve().parent


def main():
    model, _ = layout.load_model(sys.argv[1])
    blocks = Path(sys.argv[2]).read_text().strip().split("\n\n")
    rows = blocks[1].split()
    assert len(rows) == 25 and all(len(r) == 27 for r in rows) and "?" not in "".join(rows)
    order = json.loads((HERE.parent / "key.json").read_text())["order"]
    h, n = 25, 675
    wire = [""] * n
    for c, place in enumerate(order):
        for i in range(h):
            wire[place * h + i] = rows[i][c]
    wire = "".join(wire)
    rng = random.Random(1919)
    out = ["run\tscore\tgaps found\tgaps made"]
    for trial in range(5):
        drop = rng.randrange(40, 90)
        body = wire[170:n - 3]
        groups = [body[i:i + 5] for i in range(0, len(body), 5)]
        del groups[drop]
        noisy = []
        for g in groups:
            noisy.append("".join(chr(97 + rng.randrange(26)) if rng.random() < 1 / 12 else ch for ch in g))
        made = f"0:170 {drop}:5 {len(noisy)}:3"
        sc, gaps, _ = layout.best_fit(noisy, n, order, model)
        out.append(f"damaged {trial + 1}\t{sc:.1f}\t{layout.describe(gaps)}\t{made}")
        x = list("".join(noisy))
        rng.shuffle(x)
        sh = ["".join(x[i:i + 5]) for i in range(0, len(x), 5)]
        sc, gaps, _ = layout.best_fit(sh, n, order, model)
        out.append(f"shuffled {trial + 1}\t{sc:.1f}\t{layout.describe(gaps)}\t")
    (HERE / "control.tsv").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
