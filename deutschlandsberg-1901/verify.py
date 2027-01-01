"""Check that the reading is what the frozen text and the key give. Standard library only.

Fails (exit 1) if a frozen file has changed, if the key is not the alphabet in order over the
cells, if a word's key output or reading is not what the key and the listed edits produce, if an
edit marked `alt` is not a reading one of the blind readers gave, or if the counts in this file's
last lines are not the counts of words.tsv."""
import csv, hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
def path(*p): return os.path.join(HERE, *p)
def tsv(name): return list(csv.DictReader(open(path(name), encoding="utf-8"), delimiter="\t"))
bad = []
def check(ok, msg):
    if not ok: bad.append(msg)

# 1. frozen files
for line in open(path("FROZEN.sha256")):
    h, name = line.split()
    got = hashlib.sha256(open(path(name), "rb").read()).hexdigest()
    check(got == h, f"{name} has changed since the freeze")

# 2. the key is a b c ... z over the thirteen cells, undotted then dotted
CELLS = ["BR", "LBR", "LB", "TBR", "TLBR", "TLB", "TR", "TLR", "TL", "VD", "VR", "VL", "VU"]
ALPHA = "abcdefghijklmnopqrstuvwxyz"
key = {r["sign"]: r["letter"] for r in tsv("key.tsv")}
check(key == {f"{c}.{d}": ALPHA[2 * i + d] for i, c in enumerate(CELLS) for d in (0, 1)}, "key.tsv is not the alphabet in order")

# 3. words from the frozen text
rows = tsv("transcription.tsv")
words = []
for r in rows:
    if r["gap_before"] == "/" or not words or words[-1][0]["line"] != r["line"]:
        words.append([])
    words[-1].append(r)
edits = {e["id"]: e for e in tsv("edits.tsv")}
table = tsv("words.tsv")
check(len(table) == len(words), "words.tsv does not have one row per word")
counts = {}
for n, (w, t) in enumerate(zip(words, table), 1):
    out = "".join(key.get(r["sign"], "*") for r in w)
    check(out == t["key_output"], f"word {n}: key output is {out}, words.tsv says {t['key_output']}")
    check(" ".join(r["sign"] for r in w) == t["signs"], f"word {n}: signs differ from the frozen text")
    kinds, letters = [], ""
    for r in w:
        e = edits.get(r["id"])
        if not e:
            letters += key.get(r["sign"], "*"); continue
        check(e["frozen"] == r["sign"], f"{r['id']}: edit says the frozen sign is {e['frozen']}, it is {r['sign']}")
        kinds.append(e["kind"])
        if e["kind"] == "alt":
            check(e["used"] in r["alternatives"].split(), f"{r['id']}: {e['used']} is not a reading any blind reader gave")
            letters += key[e["used"]]
        elif e["kind"] == "slip":
            check(len(w) > 1, f"{r['id']}: a slip cannot be a whole word")
            letters += key[e["used"]]
        elif e["kind"] in ("mark", "struck"):
            check(r["sign"] == "X", f"{r['id']}: only an unclassified sign can be a mark")
        else:
            check(False, f"{r['id']}: unknown kind {e['kind']}")
    st = t["status"]
    # sense: the word needs a reader's alternative that the cut-out does not support; listed, not counted
    want = {"read": set(), "alt": {"alt"}, "sense": {"alt"}, "mark": {"mark", "alt"}, "slip": {"slip", "struck", "alt"}}
    if st == "hole":
        pass
    else:
        check(st in want, f"word {n}: unknown status {st}")
        check(set(kinds) <= want.get(st, set()) and (st == "read") == (not kinds), f"word {n}: status {st} does not fit its edits {kinds}")
        if st == "mark": check("mark" in kinds, f"word {n}: status mark without a mark")
        if st == "slip": check(kinds.count("slip") == 1, f"word {n}: a slip is one sign")
        reading = re.sub(r"[^a-z]", "", t["reading"].lower())
        check(letters == reading, f"word {n}: the key and edits give {letters}, the reading is {reading}")
    counts[st] = counts.get(st, 0) + 1
check(set(edits) <= {r["id"] for r in rows}, "edits.tsv names an id that is not in the text")

total = len(words)
EXPECT = {"read": 21, "alt": 3, "sense": 1, "mark": 2, "slip": 1, "hole": 2}
check(counts == EXPECT, f"counts are {counts}, expected {EXPECT}")
if bad:
    print("FAIL"); [print(" -", b) for b in bad]; sys.exit(1)
a = counts["read"]; b = a + counts["alt"]; b2 = b + counts["sense"]; c = b2 + counts["mark"]; d = c + counts["slip"]
print(f"{total} cipher words, {len(rows)} signs")
print(f"  as frozen, no alternative used:            {a} of {total} ({100*a/total:.1f}%)   <- the count")
print(f"  with the three probable words:             {b} of {total} ({100*b/total:.1f}%)")
print(f"  if herzhaften is allowed (no dot at 4.11): {b2} of {total} ({100*b2/total:.1f}%)   <- most DESIGN.md allows")
print(f"  if the three marks are not letters:        {c} of {total} ({100*c/total:.1f}%)")
print(f"  if schreibe (b for h, a struck sign) too:  {d} of {total} ({100*d/total:.1f}%)")
print(f"  never counted: {counts['hole']} (ohne written one; Kutt). The bar for deciphered is 85%: not met.")
