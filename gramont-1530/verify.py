#!/usr/bin/env python3
"""Decode the two Gramont letters and check every reading and count.

    uv run python gramont-1530/verify.py            # exits non-zero if anything is stale
    uv run python gramont-1530/verify.py --write    # rewrite decryption.txt and counts.json

Checks: the hashes of the transcriptions; that the letters of words.txt are exactly what the key gives, sign by
sign; that every word holding an unread or unvalued sign is marked ^ (a hole, CONVENTIONS.md section 7); that every
other word with a sign a reader doubted is marked * (probable, also a hole), unless a person settled it; and the counts. cipherkit.keyread is not used because the sign labels here contain dots and one sign has two values
(BB: con or com). Not checked, because it is a judgement: that an unmarked word is a real word, rightly placed.
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = {
    "no21": {"transcription.txt": "0f566a073e6fd1672dcd0a2902e30bb4463e7c3002edea9beb33a7a384a40241"},
    "no22": {"transcription-p1.txt": "a5fc0483b3564c2f23b78eab78ab2a9bec794b22affbfe27d2b11e6e83372aa1",
             "transcription-p2.txt": "0b6ded3fb639d44a2110dd42b6db4b2c008681e4a9b5a03f15e3d142a093a5bf"},
}
PERSON = {("no21", "L04", 1)}   # settled by a person's look at the shape (sign-check.tsv)


def table(name):
    lines = [l for l in (HERE / name).read_text().splitlines() if l and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE))


def bare(token):
    first = token.split("/")[0]
    return first if first == "U:" else first.strip("[]").rstrip(".") or "?"


def load():
    key = {r["label"]: r["value"] for r in table("key.tsv")}
    basis = {}
    for r in table("key-corrections.tsv"):
        if key.get(r["label"], "") != r["published"]:
            sys.exit(f"key-corrections.tsv: {r['label']} is {key.get(r['label'])!r} in key.tsv")
        key[r["label"]] = r["value"]
        basis[r["label"]] = r["basis"]
    return key, basis


def read_lines(folder, letter):
    out = []
    for name, sha in FROZEN[letter].items():
        raw = (folder / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != sha:
            sys.exit(f"{letter}/{name} differs from the frozen text")
        for l in raw.decode().splitlines():
            if l and not l.startswith("#"):
                line, body = re.match(r"(L\d\d)(?: \||:) (.*)", l).groups()
                out.append((line, body.split()))
    return out


def value(sign, key):
    return key.get(sign, "?" if sign == "?" else f"<{sign}>")


def match(target, signs, key):
    """Fewest signs from the start of `signs` whose values spell `target`."""
    states, frontier = {(0, 0)}, [(0, 0)]
    ends = []
    while frontier:
        at, i = frontier.pop()
        if at == len(target):
            ends.append(i)
        if i < len(signs):
            v = value(signs[i], key)
            for part in (v.split("/") if v == "con/com" else [v]):
                nxt = (at + len(part), i + 1)
                if target.startswith(part, at) and nxt not in states:
                    states.add(nxt)
                    frontier.append(nxt)
    return min(ends) if ends else None


def check(letter, key, basis):
    folder = HERE / "letters" / letter
    text = read_lines(folder, letter)
    rows = [l for l in (folder / "words.txt").read_text().splitlines() if l and not l.startswith("#")]
    if len(rows) != len(text):
        sys.exit(f"{letter}: {len(rows)} lines of words for {len(text)} lines of cipher")
    words, dec, current, total = [], [], None, 0
    for (line, tokens), row in zip(text, rows):
        signs = [bare(t) for t in tokens]
        total += len(signs)
        dec.append(f"{line} | " + "".join({"con/com": "(con/com)"}.get(value(s, key), value(s, key)) for s in signs))
        i = 0
        for w in row.split():
            n = match(re.sub(r"[\^*]", "", w).rstrip("-").replace("<?>", "?"), signs[i:], key)
            if n is None:
                sys.exit(f"{letter} {line}: {w!r} is not what the key gives at sign {i + 1}")
            used = [(tokens[k], signs[k], line, k + 1) for k in range(i, i + n)]
            i += n
            while used and key.get(used[0][1]) == "":     # a null standing before the word is not part of it
                used.pop(0)
            if current is None:
                current = {"word": "", "signs": [], "line": line}
            current["word"] += w
            current["signs"] += used
            if not w.endswith("-"):
                if current["word"] != "<GR>":       # the flourish that opens and closes no. 22
                    words.append(current)
                current = None
        if any(value(s, key) for s in signs[i:]):
            sys.exit(f"{letter} {line}: signs left over from {i + 1}")
    for w in words:
        if "^" not in w["word"] and any(s not in key for _, s, _, _ in w["signs"]):
            sys.exit(f"{letter} {w['line']}: {w['word']} holds a sign without a value and is not marked ^")
        doubted = any("/" in t and (letter, l, k) not in PERSON for t, _, l, k in w["signs"])
        if "^" not in w["word"] and doubted != ("*" in w["word"]):
            sys.exit(f"{letter} {w['line']}: {w['word']}: * must mark exactly the words with a doubted sign")
    n = len(words)
    holes = [w for w in words if "^" in w["word"]]
    probable = [w for w in words if "*" in w["word"]]
    read = [w for w in words if "^" not in w["word"] and "*" not in w["word"]]

    def without(test):
        lost = sum(any(test(*s) for s in w["signs"]) for w in read)
        return {"read": len(read) - lost, "share": round((len(read) - lost) / n, 3)}

    counts = {
        "signs": total, "cipher_words": n, "holes": len(holes), "probable": len(probable), "read": len(read), "read_share": round(len(read) / n, 3),
        "if_not_counted": {
            "words with a sign n": without(lambda t, s, l, k: s == "n"),
            "words with any value fixed by context": without(lambda t, s, l, k: basis.get(s) == "context"),
            "words with any value not in the published tables": without(lambda t, s, l, k: s in basis),
        },
        "hole_list": [f"{w['line']} {w['word'].replace('^', '')}" for w in holes],
        "probable_list": [f"{w['line']} {w['word'].replace('*', '')}" for w in probable],
    }
    head = f"# {letter}: the key applied sign by sign, nothing edited; nulls give nothing, ? is an unread sign, <X> a sign without a value\n"
    return head + "\n".join(dec) + "\n", counts


def main(argv):
    key, basis = load()
    for letter in FROZEN:
        dec, counts = check(letter, key, basis)
        folder = HERE / "letters" / letter
        cj = json.dumps(counts, indent=1, ensure_ascii=False) + "\n"
        for name, new in (("decryption.txt", dec), ("counts.json", cj)):
            path = folder / name
            if "--write" in argv:
                path.write_text(new)
            elif not path.exists() or path.read_text() != new:
                sys.exit(f"{letter}/{name} is stale; run with --write")
        print(f"{letter}: {counts['signs']} signs, {counts['read']} of {counts['cipher_words']} words "
              f"({100 * counts['read_share']:.1f}%), {counts['probable']} probable")
        for k, v in counts["if_not_counted"].items():
            print(f"   {k} as holes: {v['read']} ({100 * v['share']:.1f}%)")


if __name__ == "__main__":
    main(sys.argv[1:])
