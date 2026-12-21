"""Make the frozen transcription from the three blind passes, by a rule fixed before pass C was read.

    uv run python kopp-1920-483/solve/consolidate.py           # writes transcription.txt and FROZEN.sha256

Rule (written 21 Dec 2026, after passes A and B and before pass C arrived; one change after C arrived, in
point 1: C wrote the closing figure as 4/4/500, so any token with a figure is now treated as clear):
1. Clear words (line 4's spelled-out indicator, the closing number: any token with a figure) are copied
   in {braces} and not used.
2. Groups are aligned by position in the line. Every line must have the same number of groups in all
   three passes; if not, the script stops and the line is settled by hand (recorded in README).
3. A group's length is the length most readers give its first reading. A reader whose first reading has
   another length does not vote on its letters, and that reading is kept whole as an alternative.
4. Letter by letter, the letter given by at least two first readings is the frozen letter. With no such
   letter, the frozen letter is `?` (unread).
5. Every other first or second reading any reader gave, if it differs from the frozen group, is kept as
   an alternative after `/`, whole, in order A, B, C. Nothing comes from the key or the decode.
"""
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
READERS = HERE / "readers"


def load(name):
    d = json.loads((READERS / f"pass_{name}.json").read_text())
    return {int(r["line"]): r["tokens"].split() for r in d["rows"]}


CLEAR = {"tschetyre", "piat", "mil", "nil", "nol", "step", "stop", "44500", "44500-", "-"}


def split_clear(tokens):
    clear, groups = [], []
    for t in tokens:
        w = t.split("/")[0]
        (clear if w in CLEAR or any(ch.isdigit() for ch in w) else groups).append(t)
    return clear, groups


def consolidate():
    passes = {n: load(n) for n in "ABC"}
    lines = sorted(passes["A"])
    out = []
    for ln in lines:
        parts = {n: split_clear(passes[n][ln]) for n in "ABC"}
        counts = {n: len(parts[n][1]) for n in "ABC"}
        if len(set(counts.values())) != 1:
            raise SystemExit(f"line {ln}: group counts differ {counts}; settle by hand")
        groups = []
        for i in range(counts["A"]):
            reads = {n: parts[n][1][i].split("/") for n in "ABC"}
            first = {n: reads[n][0] for n in "ABC"}
            length = Counter(len(g) for g in first.values()).most_common(1)[0][0]
            voters = [g for g in first.values() if len(g) == length]
            if len(voters) < 2:
                raise SystemExit(f"line {ln} group {i + 1}: no length majority {first}")
            letters = []
            for k in range(length):
                c = Counter(g[k] for g in voters).most_common()
                letters.append(c[0][0] if c[0][1] >= 2 else "?")
            frozen = "".join(letters)
            alts = []
            for n in "ABC":
                for g in reads[n]:
                    if g != frozen and g not in alts:
                        alts.append(g)
            groups.append("/".join([frozen] + alts))
        body = " ".join(groups)
        if ln == 4:
            words = []
            for k in range(max(len(parts[n][0]) for n in "ABC")):
                seen = []
                for n in "ABC":
                    for w in (parts[n][0][k].split("/") if k < len(parts[n][0]) else []):
                        if w not in seen:
                            seen.append(w)
                words.append("/".join(seen))
            body = "{" + " ".join(words) + "} " + body
        if ln == 22:
            body = body + " {44500}"
        out.append(f"{ln} | {body}")
    head = ("# Kopp to Chicherin, radiogram 483, 13 Nov 1920. CAW-WBH I.301.8.660/7, PDF p. 40, folio 880.\n"
            "# Frozen 21 Dec 2026 from readers/pass_A.json, pass_B.json, pass_C.json by solve/consolidate.py.\n"
            "# line | groups; first reading = letter given by two or three readers, ? = no majority;\n"
            "# every other reading after /, whole; {clear words} not used.\n")
    text = head + "\n".join(out) + "\n"
    (HERE / "transcription.txt").write_text(text)
    sha = hashlib.sha256(text.encode()).hexdigest()
    (HERE / "FROZEN.sha256").write_text(f"{sha}  transcription.txt\n")
    print(sha)


if __name__ == "__main__":
    consolidate()
