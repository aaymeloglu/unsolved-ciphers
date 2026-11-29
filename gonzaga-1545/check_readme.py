"""Check the reading table in README.md against edition/*.it.txt, and count what is read.

    uv run python gonzaga-1545/check_readme.py [-v]

The Italian column must be the edition's letters in order. It may differ only in word division,
capitals, punctuation and apostrophes; code words lose their brackets. An ellipsis, a bracketed
gloss ending in a question mark, and a bare code such as [L30] or [63] stand for a run of the
edition that is not read. Everything in the edition that falls in such a run is counted as unread.
The coverage table counts each multiword code as one unit. An expansion inferred from context
stays in the doubtful column. A word is probable, not sure, when it holds any edit of the frozen shape reading other
than a supplied sign (check_edition.line_departures), or a code whose value key.tsv takes from the Vatican register;
the table marks such a word with *. Exit 1 on a text mismatch, a wrong * mark or a stale coverage table.
"""
import os
import re
import sys

import check_edition as ce
from decode import load_key

HERE = os.path.dirname(os.path.abspath(__file__))
LETTERS = {"A": ["A78r", "A78v", "A79r"], "B": ["B174r", "B174v", "B175r", "B175v"]}


def register_codes():
    """Code signs whose value key.tsv takes from the Vatican register (source column cites BAV)."""
    out = set()
    for ln in open(os.path.join(HERE, "key.tsv"), encoding="utf-8"):
        row = ln.rstrip("\n").split("\t")
        if not ln.startswith("#") and len(row) > 3 and "BAV" in row[3]:
            out.add(row[0])
    return out


def edition_units(pages):
    """The edition's word units, each with the edited cipher signs it comes from, as (page, line, sign index)."""
    key = load_key()
    chars = []                                      # (character, sign it decodes from, or None)
    for p in pages:
        frozen, cipher, ital = ce.load_page(p)
        for n, (c, it) in enumerate(zip(cipher, ital), 1):
            src = [(ch, (p, n, j)) for j, t in enumerate(c.split()) for ch in ce.squash(ce.decode_for_check(t, key))]
            k = 0
            for ch in it:
                if ch.isspace() or ch == "-":
                    chars.append((ch, None))
                else:
                    assert src[k][0] == ch, (p, n, it)
                    chars.append((ch, src[k][1]))
                    k += 1
            assert k == len(src), (p, n)
            chars.append((" ", None))
    text = "".join(ch for ch, _ in chars)
    keep = [True] * len(text)
    for m in re.finditer(r"-\s+", text):           # a word broken at the line end
        keep[m.start():m.end()] = [False] * (m.end() - m.start())
    chars = [c for c, k in zip(chars, keep) if k]
    text = "".join(ch for ch, _ in chars)
    # A single code may expand to a title with spaces, including inside an alternative.
    # Count it once in both the numerator and denominator.
    units = []
    for m in re.finditer(r"(?:\{[^}]*\}|\[[^\]]*\]|[^\s{\[])+", text):
        units.append((m.group(), {t for _, t in chars[m.start():m.end()] if t}))
    return units


def edition_words(pages):
    return [w for w, _ in edition_units(pages)]


def probable_reasons(pages):
    """For each word unit, why an AI's choice stands in it: the classes of departure from the frozen shape reading
    that fall in it (an editor or blind reader settling look-alike signs is an AI's judgment), and 'register code'
    for a code valued from the Vatican register."""
    regs, key = register_codes(), load_key()
    deps, signs = {}, {}
    for p in pages:
        frozen, cipher, _ = ce.load_page(p)
        for n, (fz, c) in enumerate(zip(frozen, cipher), 1):
            new = c.split()
            for j, t in enumerate(new):
                signs[(p, n, j)] = t
            for cls, js, _ in ce.line_departures(fz, new):
                for j in js:
                    hit = [j]
                    if not ce.squash(ce.decode_for_check(new[j], key)):     # a null: the change lands on a neighbour
                        hit = [x for x in (j - 1, j + 1) if 0 <= x < len(new)]
                    for x in hit:
                        deps.setdefault((p, n, x), set()).add(cls)
    out = []
    for w, tags in edition_units(pages):
        r = set()
        for t in tags:
            r |= deps.get(t, set())
            if signs.get(t, "").rstrip("!") in regs:
                r.add("register code")
        out.append(sorted(r))
    return out


def letters(s):
    return re.sub(r"[^a-z]", "", s.lower())


def table_cells(readme, heading):
    part = readme.split(heading, 1)[1]
    part = re.split(r"\n#{2,3} ", part, maxsplit=1)[0]
    return [ln.split("|")[2].strip() for ln in part.splitlines() if ln.startswith("| ") and not ln.startswith("| Page") and not ln.startswith("|---")]


def analyse(name, readme, inferred):
    """Align the table of one letter with the edition. Returns the word units, their status, the reasons a word is
    probable, the table text, the table characters' edition words, and the problems found."""
    pages = LETTERS[name]
    words = edition_words(pages)
    problems = []
    stream, owner = "", []                      # edition letters, and the word each belongs to
    for i, w in enumerate(words):
        body = re.sub(r"\{[^}]*\}|<[^>]*>|\?", "#", w.lower())   # a doubt, an unvalued group, an unread sign
        body = re.sub(r"[^a-z#]", "", body)
        stream += body
        owner += [i] * len(body)
    italian = " ".join(table_cells(readme, f"### Letter {name}"))
    gap = r"…|\[[^\]]*\?\]|\[L\d+\]|\[\d+\]"
    spans, last = [], 0                         # stretches of the table between gap marks
    for m in re.finditer(gap, italian):
        spans.append((last, m.start()))
        last = m.end()
    spans.append((last, len(italian)))
    pos, hit, at_char = 0, [False] * len(stream), {}     # at_char: table character -> edition word
    for a, b in spans:
        where = [k for k in range(a, b) if re.fullmatch(r"[a-z]", italian[k].lower())]
        seg = "".join(italian[k].lower() for k in where)
        if not seg:
            continue
        at = stream.find(seg, pos)
        if at < 0:
            problems.append(f"letter {name}: not in the edition: {seg[:90]!r}\n   edition from here: {stream[pos:pos + 90]!r}")
            continue
        hit[at:at + len(seg)] = [True] * len(seg)
        for d, k in enumerate(where):
            at_char[k] = owner[at + d]
        pos = at + len(seg)
    why = probable_reasons(pages)
    status = []
    for i, w in enumerate(words):
        mine = [k for k, o in enumerate(owner) if o == i]
        covered = all(hit[k] for k in mine if stream[k] != "#")
        if not covered:
            status.append("unread")
        elif w in inferred or any(stream[k] == "#" for k in mine):
            status.append("doubt")
        elif re.search(r"\w\[\w+\]|\[\w+\]\w", w):
            status.append("supplied")
        elif why[i]:
            status.append("probable")
        else:
            status.append("read")
    return words, status, why, italian, at_char, problems


def star_changes(italian, at_char, status):
    """Words of the table whose * mark is wrong: (start, end, True to add / False to remove). A table word carries *
    when it holds a letter of a probable edition word and is not already a hole ([..] or …)."""
    out = []
    for tok in re.finditer(r"\S+", italian):
        ws = {at_char[k] for k in range(tok.start(), tok.end()) if k in at_char}
        want = any(status[i] == "probable" for i in ws) and "[" not in tok.group() and "…" not in tok.group()
        if want != ("*" in tok.group()):
            out.append((tok.start(), tok.end(), want))
    return out


def main(verbose):
    readme = open(os.path.join(HERE, "README.md"), encoding="utf-8").read()
    inferred = {f"[{value}]" for value, _, confidence in load_key().values() if confidence == "inferred"}
    ok, totals = True, []
    for name in LETTERS:
        words, status, why, italian, at_char, problems = analyse(name, readme, inferred)
        for pr in problems:
            ok = False
            print(pr)
        for a, b, want in star_changes(italian, at_char, status):
            ok = False
            print(f"letter {name}: {'add' if want else 'remove'} * on {italian[a:b]!r}")
        count = {k: status.count(k) for k in ("read", "probable", "supplied", "doubt", "unread")}
        totals.append(count | {"words": len(words)})
        print(f"letter {name}: {len(words)} words: {count['read']} sure, {count['probable']} probable, {count['supplied']} with a supplied letter, "
              f"{count['doubt']} with a doubtful sign or inferred code, {count['unread']} not read")
        if verbose:
            for k in ("unread", "doubt", "supplied", "probable"):
                print(f"   {k}:", " ".join(w for w, st in zip(words, status) if st == k))
        by = {}
        for st, r in zip(status, why):
            if st == "probable":
                for c in r:
                    by[c] = by.get(c, 0) + 1
        print("   probable words by cause (a word may have several):", ", ".join(f"{k} {v}" for k, v in sorted(by.items(), key=lambda kv: -kv[1])))
    n = sum(t["words"] for t in totals)
    parts = {k: sum(t[k] for t in totals) for k in ("read", "probable", "supplied", "doubt", "unread")}
    print(f"both: {n} words: " + ", ".join(f"{v} {k} ({v / n:.1%})" for k, v in parts.items()))
    # Compare the displayed totals as well as the reading. Rounding alone can put a
    # document on the wrong side of a per-document threshold.
    for label, tally in zip(("A, 4 May", "B, 9 January", "Both"), [*totals, parts | {"words": n}]):
        values = [f"{tally['read']:,} ({tally['read'] / tally['words']:.2%})",
                  *(f"{tally[k]:,}" for k in ("probable", "supplied", "doubt", "unread", "words"))]
        row = "| " + " | ".join([label, *values]) + " |"
        if row not in readme.splitlines():
            ok = False
            print(f"coverage table differs for {label}: expected {row}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main("-v" in sys.argv))
