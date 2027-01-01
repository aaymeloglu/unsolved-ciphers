"""Check the reading of the fourth continuation and the last part of Chicherin's cable of 20 December 1919, and print the count.

    uv run python chicherin-1919-316/verify.py

All mechanical:
- transcription.txt has the SHA-256 in FROZEN.sha256;
- every edit in edits.tsv starts from the frozen first reading and either takes a reading a blind
  reader gave for the same group, of the same length (`alt`), or leaves the group out of the text
  as a false start by the sender, sent again as the next group (`surplus`);
- layout.tsv places the groups of each part in its rectangle: the cells it leaves empty before a
  group are letters the station did not take down. Groups and empty cells together fill exactly the
  number of letters the part's indicator gives;
- second.tsv puts a group that another station took down into cells the part's own station left
  empty; a word that holds such a cell is never counted as read;
- the column order in key.json, applied to that rectangle, gives exactly the letters of
  words_<part>.tsv in order, with `?` for every cell not received or not read;
- the counts printed at the end, from the marks in the words files.

Not mechanical, and the business of the review: that a word marked read is a Russian word in its
place, and that a word lacking or changing a letter is marked as a hole.

words_<part>.tsv columns: n, letters (as the key gives them), mark, reading, note.
  mark  ""  read: the key gives the word as it stands
        "x" separator: a lone x between words, not a word and not counted
        "?" hole: a letter is missing, wrong, unread or was never received
        "^" probable: reads only with another reader's reading of a letter (an `alt` edit) or
            with a letter from another station's copy (second.tsv); counted as a hole, and the
            count with these words read is printed beside it
        "-" lost: a run of cells none of which was received; not a word and not counted
        ">" the last word of a part, which runs on into the next part and is counted there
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


def frozen_lines():
    """{line: [[readings of group 1], ...]} for the cipher groups; {clear text} is skipped."""
    raw = (HERE / "transcription.txt").read_bytes()
    sha = (HERE / "FROZEN.sha256").read_text().split()[0]
    if hashlib.sha256(raw).hexdigest() != sha:
        raise Stale("transcription.txt differs from the frozen text")
    out = {}
    for l in raw.decode().splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        line, body = [x.strip() for x in l.split("|", 1)]
        body = re.sub(r"\{[^}]*\}", " ", body)
        out[line] = [tok.split("/") for tok in body.split()]
    return out


def tsv(name):
    with open(HERE / name, encoding="utf-8") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"))


def part_groups(part, with_alts=False):
    """The groups of one part after the declared edits; optionally also the places that rest on an alt."""
    lines = frozen_lines()
    edits = {(e["line"], int(e["group"])): e for e in tsv("edits.tsv")}
    groups, alts = [], []
    for line in part["lines"]:
        if line not in lines:
            raise Stale(f"line {line} of part {part['name']} is not in the transcription")
        for i, reads in enumerate(lines[line], 1):
            g = reads[0]
            if set(g) == {"?"}:
                # A box of dots: letters the operator marked as missed. It stands for five cells,
                # or for what is left of ten when the box before it holds six letters or four.
                prev = len(groups[-1]) if i > 1 else 5
                g = "?" * (10 - prev if prev in (4, 6) else 5)
            e = edits.get((line, i))
            if e:
                if e["frozen"] != reads[0]:
                    raise Stale(f"edit {line}.{i}: frozen reading is {reads[0]}, not {e['frozen']}")
                if e["kind"] == "surplus":
                    if e["taken"]:
                        raise Stale(f"edit {line}.{i}: a surplus group takes no reading")
                    groups.append("")
                    continue
                if e["kind"] != "alt":
                    raise Stale(f"edit {line}.{i}: unknown kind {e['kind']}")
                if e["taken"] not in reads[1:]:
                    raise Stale(f"edit {line}.{i}: {e['taken']} is not a blind reader's alternative")
                if len(e["taken"]) != len(g):
                    raise Stale(f"edit {line}.{i}: an alt may not change the length of a group")
                changed = [k for k, (a, b) in enumerate(zip(g, e["taken"])) if a != b]
                alts.append((len(groups), changed, f"{line}.{i}"))
                g = e["taken"]
            groups.append(g)
    all_lines = {(l, i) for l in lines for i in range(1, len(lines[l]) + 1)}
    stray = [k for k in edits if k not in all_lines]
    if stray:
        raise Stale(f"edits for groups not in the transcription: {sorted(stray)}")
    return (groups, alts) if with_alts else groups


def wire(part):
    """The part as transmitted: received letters in place, `?` for every cell left empty.

    Also returns the wire positions that rest on an alt edit, and those that come from another
    station's copy."""
    groups, alts = part_groups(part, with_alts=True)
    gaps = {int(r["before_group"]): int(r["cells"]) for r in tsv("layout.tsv") if r["part"] == part["name"]}
    if any(k < 0 or k > len(groups) for k in gaps):
        raise Stale(f"layout.tsv: part {part['name']} has a gap outside its {len(groups)} groups")
    out, start = [], []
    for i, g in enumerate(groups):
        out.append("?" * gaps.get(i, 0))
        start.append(sum(map(len, out)))
        out.append(g)
    out.append("?" * gaps.get(len(groups), 0))
    text = "".join(out)
    if len(text) != part["length"]:
        raise Stale(f"part {part['name']}: groups and empty cells make {len(text)} cells; the indicator gives {part['length']}")
    alt_pos = {start[gi] + k: tag for gi, changed, tag in alts for k in changed}
    second = {}
    if (HERE / "second.tsv").exists():
        lines = frozen_lines()
        cells = list(text)
        for r in tsv("second.tsv"):
            if r["part"] != part["name"]:
                continue
            if r["line"] in part["lines"]:
                raise Stale(f"second.tsv: {r['line']} is a line of part {part['name']} itself")
            g = lines[r["line"]][int(r["group"]) - 1][0]
            at = int(r["cell"])
            if at < 0 or at + len(g) > len(cells) or set(cells[at:at + len(g)]) != {"?"}:
                raise Stale(f"second.tsv: {r['line']}.{r['group']} does not fall in cells the station left empty")
            cells[at:at + len(g)] = g
            second.update({at + k: f"{r['line']}.{r['group']}" for k in range(len(g))})
        text = "".join(cells)
    return text, alt_pos, second


def decode(ct, order):
    """Single columnar transposition, complete rectangle. order[c] is the place of plaintext column c in the read-off."""
    w = len(order)
    h, r = divmod(len(ct), w)
    if r:
        raise Stale("the part is not a complete rectangle")
    plain = [""] * len(ct)
    pos = [0] * len(ct)
    for c, place in enumerate(order):
        for i in range(h):
            plain[c + w * i] = ct[place * h + i]
            pos[place * h + i] = c + w * i
    return "".join(plain), pos


def check_part(part, order):
    ct, alt_pos, second = wire(part)
    plain, pos = decode(ct, order)
    check_rows(part, plain, len(order))
    rows = tsv(f"words_{part['name']}.tsv")
    letters = "".join(r["letters"] for r in rows)
    if letters != plain:
        k = next(i for i, (a, b) in enumerate(zip(letters + "#", plain + "#")) if a != b)
        raise Stale(f"words_{part['name']}.tsv departs from the key output at letter {k}: "
                    f"{letters[k:k + 20]!r} vs {plain[k:k + 20]!r}")
    alt_plain = {pos[k] for k in alt_pos} | {pos[k] for k in second}
    p = 0
    for r in rows:
        a, b = p, p + len(r["letters"])
        p = b
        mark, w = r["mark"], r["letters"]
        holds = any(a <= k < b for k in alt_plain)
        if mark not in ("", "x", "?", "^", "-", ">"):
            raise Stale(f"{part['name']} word {r['n']}: unknown mark {mark!r}")
        if mark == "^" and not holds:
            raise Stale(f"{part['name']} word {r['n']} is marked ^ but holds no edit")
        if holds and mark not in ("^", "?", ">"):
            raise Stale(f"{part['name']} word {r['n']} ({w}) rests on an edit or on another station's letter and is not marked ^ or ?")
        if mark == "-" and set(w) != {"?"}:
            raise Stale(f"{part['name']} word {r['n']}: only a run of cells not received is marked -")
        if mark == ">" and r is not rows[-1]:
            raise Stale(f"{part['name']} word {r['n']}: only the last word of a part can run on into the next")
        if "?" in w and mark not in ("?", "-", ">"):
            raise Stale(f"{part['name']} word {r['n']} holds a cell not received or not read and is not marked ?")
        if mark == "x" and w != "x":
            raise Stale(f"{part['name']} word {r['n']}: only a lone x is a separator")
    words = [r for r in rows if r["mark"] not in ("x", "-", ">")]
    read = sum(r["mark"] == "" for r in words)
    probable = sum(r["mark"] == "^" for r in words)
    got = sum(ch != "?" for ch in ct) - len(second)
    surplus = sum(e["kind"] == "surplus" and e["line"] in part["lines"] for e in tsv("edits.tsv"))
    return {"name": part["name"], "cells": len(ct), "received": got, "second": len(second), "surplus": surplus,
            "words": len(words), "read": read, "probable": probable,
            "edits": len(set(alt_pos.values()))}


def check_rows(part, plain, width):
    """rows_<part>.txt, where there is one, is the key output under layout.tsv, `width` letters to the row."""
    rows_file = HERE / f"rows_{part['name']}.txt"
    if not rows_file.exists():
        return False
    want = [plain[i:i + width] for i in range(0, len(plain), width)]
    got = [l.split()[-1] for l in rows_file.read_text().splitlines() if l.strip() and not l.startswith("#")]
    if got != want:
        raise Stale(f"rows_{part['name']}.txt is not what the key gives under layout.tsv")
    return True


def main():
    key = json.loads((HERE / "key.json").read_text())
    order = key["order"]
    if sorted(order) != list(range(len(order))):
        raise Stale("key.json order is not a permutation")
    print("transcription.txt matches FROZEN.sha256")
    tot = {"words": 0, "read": 0, "probable": 0}
    for part in key["parts"]:
        if not part.get("read"):
            if (HERE / f"rows_{part['name']}.txt").exists():
                ct, _, _ = wire(part)
                plain, _ = decode(ct, order)
                check_rows(part, plain, len(order))
                print(f"{part['name']} part ({part['indicator']}): {sum(ch != '?' for ch in ct)} of {len(ct)} letters received and read; "
                      f"rows_{part['name']}.txt is the key output under layout.tsv; not counted")
            continue
        r = check_part(part, order)
        extra = ""
        if r["surplus"]:
            extra += f"; {r['surplus']} more groups left out as false starts by the sender"
        if r["second"]:
            extra += f"; {r['second']} more letters from another station's copy"
        print(f"{r['name']} part ({part['indicator']}): {r['received']} of {r['cells']} letters received and read{extra}; "
              f"the {len(order)}-column order reproduces words_{r['name']}.tsv letter for letter ({r['edits']} edits)")
        print(f"  words with a received letter: {r['words']}; read as the key gives them: {r['read']} "
              f"= {100 * r['read'] / r['words']:.1f}%; with the {r['probable']} probable words: {r['read'] + r['probable']}")
        for k in tot:
            tot[k] += r[k]
    names = " and ".join(p["name"] for p in key["parts"] if p.get("read"))
    print(f"counted ({names}): {tot['read']} of {tot['words']} words read = {100 * tot['read'] / tot['words']:.1f}%; "
          f"with the {tot['probable']} probable words {tot['read'] + tot['probable']} "
          f"= {100 * (tot['read'] + tot['probable']) / tot['words']:.1f}%")
    print("class:", "solved" if tot["read"] >= 0.85 * tot["words"] else "partial")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Stale as e:
        print("STALE:", e)
        sys.exit(1)
