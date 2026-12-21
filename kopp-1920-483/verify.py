"""Check the reading of radiogram 483 from the frozen transcription, and print the count.

    uv run python kopp-1920-483/verify.py

All mechanical:
- transcription.txt has the SHA-256 in FROZEN.sha256;
- every edit in edits.tsv starts from the frozen first reading: `drop` removes a group the operator
  wrote twice in a row (the first copy is counted), `pad` adds `?` to a short group, `alt` takes a
  second reading a blind reader gave (after `/` in the frozen text);
- after the edits the body is exactly the length the indicator gives (500 letters);
- the column order in key.json, applied to that body, gives exactly the letters of words.tsv in order;
- the counts printed at the end, from the marks in words.tsv.

Not mechanical, and the business of the review: that a word marked read is a Russian word in its
place, and that a word lacking or changing a letter is marked as a hole.

words.tsv columns: n, letters (as the key gives them), mark, reading, note.
  mark  ""  read: the key gives the word as it stands
        "x" separator: a lone x between words, not a word and not counted (as upstream counts)
        "?" hole: a letter is missing, wrong, or unread
        "^" probable: reads only with a blind reader's second reading of a sign (an `alt` edit);
            counted as a hole, and the count with these words read is printed beside it
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


class Stale(Exception):
    pass


def frozen_sha():
    line = (HERE / "FROZEN.sha256").read_text().split()
    return line[0]


def groups():
    """[(line, index, [readings])] for the cipher groups; clear words in {braces} are skipped."""
    raw = (HERE / "transcription.txt").read_bytes()
    if hashlib.sha256(raw).hexdigest() != frozen_sha():
        raise Stale("transcription.txt differs from the frozen text")
    out = []
    for l in raw.decode().splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        line, body = [x.strip() for x in l.split("|", 1)]
        body = re.sub(r"\{[^}]*\}", " ", body)
        for i, tok in enumerate(body.split(), 1):
            out.append((int(line), i, tok.split("/")))
    return out


def body():
    """The 500-letter body after the declared edits, and the stream index of every alt."""
    edits = {}
    with open(HERE / "edits.tsv", encoding="utf-8") as f:
        for row in csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"):
            edits[(int(row["line"]), int(row["group"]))] = row
    seen = set()
    stream, alts = "", []
    flat = groups()
    for k, (line, i, reads) in enumerate(flat):
        e = edits.get((line, i))
        g = reads[0]
        if e:
            seen.add((line, i))
            if e["frozen"] != g:
                raise Stale(f"edit {line}.{i}: frozen reading is {g}, not {e['frozen']}")
            kind = e["kind"]
            if kind == "drop":
                # a repeat: the same group one place back (single) or two places back (a pair)
                if not any(k - d >= 0 and flat[k - d][2][0] == g for d in (1, 2)):
                    raise Stale(f"edit {line}.{i}: {g} does not repeat the group one or two places back")
                continue
            if kind == "pad":
                if len(e["taken"]) != 5 or e["taken"].replace("?", "") != g or len(g) != 4:
                    raise Stale(f"edit {line}.{i}: a pad must add one ? to a four-letter group")
                g = e["taken"]
            elif kind == "alt":
                if e["taken"] not in reads[1:]:
                    raise Stale(f"edit {line}.{i}: {e['taken']} is not a blind reader's alternative")
                # only the letters the second reading changes rest on it
                for k, ch in enumerate(e["taken"]):
                    if k >= len(g) or g[k] != ch:
                        alts.append((len(stream) + k, len(stream) + k + 1, f"{line}.{i}"))
                g = e["taken"]
            else:
                raise Stale(f"edit {line}.{i}: unknown kind {kind}")
        if len(g) != 5:
            raise Stale(f"group {line}.{i} ({g}) has {len(g)} letters and no edit")
        stream += g
    missing = set(edits) - seen
    if missing:
        raise Stale(f"edits for groups not in the transcription: {sorted(missing)}")
    return stream.upper(), alts


def decode(ct, order):
    """Single columnar transposition. order[c] is the place of plaintext column c in the read-off."""
    w, n = len(order), len(ct)
    h, r = divmod(n, w)
    col = [0] * w
    for c, place in enumerate(order):
        col[place] = c
    plain, o = [""] * n, 0
    for place in range(w):
        c = col[place]
        for i in range(h + (c < r)):
            plain[c + w * i] = ct[o]
            o += 1
    return "".join(plain)


def main():
    key = json.loads((HERE / "key.json").read_text())
    order = key["order"]
    if sorted(order) != list(range(len(order))):
        raise Stale("key.json order is not a permutation")
    ct, alts = body()
    if len(ct) != key["length"]:
        raise Stale(f"body has {len(ct)} letters after the edits; the indicator gives {key['length']}")
    plain = decode(ct, order)
    rows = []
    with open(HERE / "words.tsv", encoding="utf-8") as f:
        rows = list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"))
    letters = "".join(r["letters"] for r in rows).upper()
    if letters != plain:
        k = next(i for i, (a, b) in enumerate(zip(letters + "#", plain + "#")) if a != b)
        raise Stale(f"words.tsv departs from the key output at letter {k}: "
                    f"{letters[k:k+20]!r} vs {plain[k:k+20]!r}")
    # every alt edit must sit in a ^ or ? word, and every ^ word must hold one
    spans, p = [], 0
    for r in rows:
        spans.append((p, p + len(r["letters"]), r))
        p += len(r["letters"])
    # map stream positions (ciphertext order) of alt letters to plaintext positions
    w, n = len(order), len(ct)
    h, rr = divmod(n, w)
    col = [0] * w
    for c, place in enumerate(order):
        col[place] = c
    pos_of, o = [0] * n, 0
    for place in range(w):
        c = col[place]
        for i in range(h + (c < rr)):
            pos_of[o] = c + w * i
            o += 1
    alt_plain = {pos_of[k] for a, b, _ in alts for k in range(a, b)}
    for a, b, r in spans:
        holds = any(a <= k < b for k in alt_plain)
        if r["mark"] == "^" and not holds:
            raise Stale(f"word {r['n']} is marked ^ but holds no alt edit")
        if holds and r["mark"] not in ("^", "?", "x"):
            raise Stale(f"word {r['n']} ({r['letters']}) rests on an alt edit and is not marked ^ or ?")
        if "?" in r["letters"] and r["mark"] != "?":
            raise Stale(f"word {r['n']} holds an unread letter and is not marked ?")
        if r["mark"] not in ("", "x", "?", "^"):
            raise Stale(f"word {r['n']}: unknown mark {r['mark']!r}")
        if r["mark"] == "x" and r["letters"].upper() != "X":
            raise Stale(f"word {r['n']}: only a lone x is a separator")
    words = [r for r in rows if r["mark"] != "x"]
    read = sum(r["mark"] == "" for r in words)
    probable = sum(r["mark"] == "^" for r in words)
    total = len(words)
    n_alt = len({a[2] for a in alts})
    print(f"transcription.txt matches FROZEN.sha256; {len(ct)} letters after the drop/pad edits and {n_alt} alt edits")
    print(f"key.json order ({len(order)} columns) reproduces words.tsv letter for letter")
    print(f"cipher words: {total} (lone x separators not counted)")
    print(f"read as the key gives them: {read} of {total} = {100 * read / total:.1f}%")
    print(f"with the {probable} probable words also read: {read + probable} of {total} = "
          f"{100 * (read + probable) / total:.1f}%")
    bar = 0.95 * total
    print("class:", "solved" if read >= bar else "partial", f"(95% bar = {bar:.1f} words)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Stale as e:
        print("STALE:", e)
        sys.exit(1)
