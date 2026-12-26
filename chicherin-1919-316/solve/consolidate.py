"""Make the frozen transcription from the three blind passes of each sheet set.

    python3 chicherin-1919-316/solve/consolidate.py     # writes transcription.txt and FROZEN.sha256

Rule, written on 26 Dec 2026 before any pass had been returned:
1. Lines are taken in the order of the sheets: station 16 (PDF pp. 118, 119), then station 9
   (pp. 47, 48), then station 9's partial repeat (p. 16), which is a witness and is not counted.
2. Clear text is copied in {braces} and not used: any token with a figure, the service words in
   CLEAR, a lone mark between groups (. - :), and the whole of line p119-L14 (the operator's note
   about a missing group). A box of dots is a group the operator missed and is kept.
3. Groups are aligned by position in the line. If the readers give a line different numbers of
   groups, the readers who agree on the number vote and the other reading of the line is kept in a
   comment under it; if no two agree, the script stops and the line is settled by hand (README).
4. A group's length is the length most voting readers give its first reading. A reader whose first
   reading has another length does not vote on its letters; that reading is kept as an alternative.
5. Letter by letter, the letter at least two first readings give is the frozen letter. With no such
   letter it is `?`. A dot the operator wrote for a letter he missed, and a reader's `?`, are both
   written `?`.
6. Every other first or second reading a reader gave is kept whole after `/`, in the order A, B, C.
   Nothing comes from a key or a decode.
"""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
READERS = HERE / "readers"
SETS = ["s16", "s9"]
ORDER = ["p118", "p119", "p047", "p048", "p016"]
CLEAR = {"there", "ttere", "tere", "r1", "rt", "r", "group", "graup", "groupe", "after", "pse", "qsl", "stop",
         "nr", "kutenplan", "kutenplau", "katenplau", "katenplan", "-", ".", "oxe", "de", "ptg", "kk"}
ALL_CLEAR_LINES = {"p119-L14"}


def norm(tok):
    """A dot written for a missed letter becomes ?; a lone mark between groups stays as it is."""
    if not re.search(r"[a-z?]", tok.lower()) and len(tok) == 1:
        return tok
    return "/".join(re.sub(r"[.?]", "?", t) for t in tok.lower().split("/"))


def load(st, name):
    d = json.loads((READERS / f"pass_{name}_{st}.json").read_text())
    return {r["line"]: [norm(t) for t in r["tokens"].split()] for r in d["rows"]}


def is_clear(tok):
    w = tok.split("/")[0]
    return w in CLEAR or any(ch.isdigit() for ch in w) or (len(w) == 1 and not w.isalpha() and w != "?")


def split(line, tokens):
    if line in ALL_CLEAR_LINES:
        return tokens, []
    return [t for t in tokens if is_clear(t)], [t for t in tokens if not is_clear(t)]


def consolidate():
    out = []
    for st in SETS:
        passes = {n: load(st, n) for n in "ABC"}
        lines = sorted(passes["A"], key=lambda l: (ORDER.index(l[:4]), l))
        for ln in lines:
            if not re.search(r"-L\d+$", ln):
                continue
            parts = {n: split(ln, passes[n].get(ln, [])) for n in "ABC"}
            counts = Counter(len(parts[n][1]) for n in "ABC")
            want, votes = counts.most_common(1)[0]
            if votes < 2:
                raise SystemExit(f"{ln}: group counts differ {dict((n, len(parts[n][1])) for n in 'ABC')}; settle by hand")
            voters = [n for n in "ABC" if len(parts[n][1]) == want]
            groups = []
            for i in range(want):
                reads = {n: parts[n][1][i].split("/") for n in voters}
                first = {n: reads[n][0] for n in voters}
                length = Counter(len(g) for g in first.values()).most_common(1)[0][0]
                same = [g for g in first.values() if len(g) == length]
                letters = []
                for k in range(length):
                    c = Counter(g[k] for g in same).most_common()
                    letters.append(c[0][0] if c[0][1] >= 2 else "?")
                frozen = "".join(letters)
                alts = []
                for n in voters:
                    for g in reads[n]:
                        if g != frozen and g not in alts:
                            alts.append(g)
                groups.append("/".join([frozen] + alts))
            clear = []
            for n in "ABC":
                for w in parts[n][0]:
                    w = w.split("/")[0]
                    if w not in clear and (len(w) > 1 or w.isalnum()):
                        clear.append(w)
            body = " ".join(groups)
            if clear:
                body = (body + " " if body else "") + "{" + " ".join(clear) + "}"
            out.append(f"{ln} | {body}")
            for n in "ABC":
                if n not in voters:
                    out.append(f"#   reader {n} gives this line {len(parts[n][1])} groups: {' '.join(parts[n][1])}")
    head = ("# Chicherin to Litvinov, Polish radio no. 316 of 21 Dec 1919 and the last part of the same cable.\n"
            "# CAW-WBH I.301.8.653 part 2: station 16, PDF pp. 118-119; station 9, pp. 47-48; station 9's partial repeat, p. 16.\n"
            "# Frozen 26 Dec 2026 from readers/pass_[ABC]_s16.json and pass_[ABC]_s9.json by solve/consolidate.py.\n"
            "# line | groups; first reading = letter given by two or three readers, ? = no majority or a dot on the form;\n"
            "# every other reading after /, whole; {clear text} not used.\n")
    text = head + "\n".join(out) + "\n"
    (HERE / "transcription.txt").write_text(text)
    sha = hashlib.sha256(text.encode()).hexdigest()
    (HERE / "FROZEN.sha256").write_text(f"{sha}  transcription.txt\n")
    print(sha)


if __name__ == "__main__":
    consolidate()
