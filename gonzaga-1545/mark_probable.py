"""Put the * mark on the words of the README reading table that check_readme.py counts as probable, and take it off
the others. Run after the edition or the key changes, then check_readme.py.

    uv run python gonzaga-1545/mark_probable.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_readme as cr  # noqa: E402
from decode import load_key  # noqa: E402


def main():
    path = os.path.join(HERE, "README.md")
    readme = open(path, encoding="utf-8").read()
    inferred = {f"[{v}]" for v, _, c in load_key().values() if c == "inferred"}
    for name in cr.LETTERS:
        _, status, _, italian, at_char, problems = cr.analyse(name, readme, inferred)
        if problems:
            sys.exit("\n".join(problems))
        add, drop = set(), set()
        for a, b, want in cr.star_changes(italian, at_char, status):
            if want:
                add.add(max(k for k in range(a, b) if k in at_char) + 1)
            else:
                drop |= {k for k in range(a, b) if italian[k] == "*"}
        heading = f"### Letter {name}"
        pre, part = readme.split(heading, 1)
        m = re.search(r"\n#{2,3} ", part)
        sec, post = (part[:m.start()], part[m.start():]) if m else (part, "")
        off, out = 0, []
        for ln in sec.split("\n"):
            if ln.startswith("| ") and not ln.startswith("| Page") and not ln.startswith("|---"):
                cols = ln.split("|")
                cell = cols[2].strip()
                new = "".join(("*" if off + k in add else "") + ("" if off + k in drop else ch) for k, ch in enumerate(cell))
                new += "*" if off + len(cell) in add else ""
                off += len(cell) + 1
                cols[2] = f" {new} "
                ln = "|".join(cols)
            out.append(ln)
        readme = pre + heading + "\n".join(out) + post
        print(f"letter {name}: {len(add)} marks added, {len(drop)} removed")
    open(path, "w", encoding="utf-8").write(readme)


if __name__ == "__main__":
    main()
