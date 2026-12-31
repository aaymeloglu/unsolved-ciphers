"""Merge the blind readings into one frozen transcription.

    python3 merge.py [--second-hand] [--one-r] OUT_PREFIX r1.tsv r2.tsv [r3.tsv]

Shape rules applied to every reading alike, none of them using a value: a lone 5-shape is written s (the two
cannot be told apart), a dotted y is y, a lone b is 6 (this 6 has a tall stem), a loose dot before a 7 is joined to it (.7e),
a lone 3 is joined to the figure after it (3 4+ is 34+), `_*` is `*`, one short slash sign is `/`, and a lone stroke 1. is the double slash `//`. 106, and 88 or 77 with a
vowel mark and no cross, are two signs (10 6, 8 8+). A tick written ~\\ is `, a wavy bar ~m over a sign is ^. With
--second-hand (nos. 49, 67, 89, 115, 146, 151, 153, 161, 163, 165, 167, 168, 176, 240, 242) a g or q with no vowel mark is a 9 with a long straight tail. The sign two readers
share is taken; with no two alike the first reader's. The first two readers had no way to write a looped bar, so where
they have a crossed bar (15*) and the third a looped one (15&) the third is taken. Every place where the readers differ goes to PREFIX.doubts.tsv.
With --one-r (the letters in the first hand that are only partly in cipher) an x with a mark after it is r: some readers
wrote r for this hooked sign and others x, on the same shape, and the sound x has its own number, 27.
"""
import collections, difflib, re, sys

SECOND = "--second-hand" in sys.argv
ONE_R = "--one-r" in sys.argv

def norm(t):
    t = t.replace("?", "").replace("_*", "*")
    t = re.sub(r"^5(?=\D|$)", "s", t)
    t = re.sub(r"^y'$", "y", t)
    t = re.sub(r"^([ay])~v$", r"\1v", t)
    t = t.replace("_:", ":_").replace("^:", ":^").replace("~\\", "`").replace("^~2", "~2").replace("~P", "~p").replace("~.", ".")
    t = re.sub(r"^(\d+[+.@e|]?)~m$", r"\1^", t)
    t = re.sub(r"^(\d+@)\.('?)$", r"\1\2", t)
    if ONE_R: t = re.sub(r"^x(?=[+.@e|])", "r", t)
    if SECOND: t = re.sub(r"^[gq](?=[`'^v_:]|$)", "9", t)
    return {",": "/", "1.": "//"}.get(t, t)

def load(f):
    d = {}
    for l in open(f, encoding="utf-8"):
        if "\t" in l:
            k, b = l.rstrip("\n").split("\t", 1)
            b = re.sub(r"(^| )\. (?=7)", r"\1.", b)
            b = re.sub(r"<([^<>]*)>\??", lambda m: "<" + m.group(1).strip().replace(" ", "~") + ">", b)
            b = re.sub(r"(^| )b(?=[+.@e|?_'^:~]|v| |$)", r"\g<1>6", b)
            b = re.sub(r"(^| )3\?? (?=[1-6])", r"\1 3", b)
            b = re.sub(r"(^| )10\??6\??(?= |$)", r"\1 10 6", b)
            b = re.sub(r"(^| )(8|7)\2(?=[+.@e|][^ ]*)(?![^ ]*\*)", r"\1\2 \2", b)
            d[k] = [norm(t) if t[0] != "<" else t for t in b.split() if t not in ("(", ")")]
    return d

def merge(rs):
    base = rs[0]; cols = [[[t] + [None] * (len(rs) - 1)] for t in base]; ins = collections.defaultdict(lambda: [""] * len(rs))
    for n, r in enumerate(rs[1:], 1):
        for op, i, j, p, q in difflib.SequenceMatcher(None, base, r, autojunk=False).get_opcodes():
            if op == "equal" or (op == "replace" and j - i == q - p):
                for a, b in zip(range(i, j), range(p, q)): cols[a][0][n] = r[b]
            elif op == "insert": ins[i][n] = " ".join(r[p:q])
            else:
                for a in range(i, j): cols[a][0][n] = "-"
                cols[i][0][n] = " ".join(r[p:q]) or "-"
    out, doubts = [], []
    def put(v):
        c = collections.Counter(x for x in v if x is not None); top, k = c.most_common(1)[0]
        take = top if k > 1 else v[0]
        if v[-1] and v[-1][:-1].isdigit() and v[-1][-1] == "&" and v[0][-1:] == "*": take = v[-1]
        if len(c) > 1: doubts.append((len(out) + 1, take, v))
        out.extend(t for t in take.split() if t != "-")
    for i, c in enumerate(cols):
        if i in ins: put([x or "-" for x in ins[i]])
        put(c[0])
    if len(cols) in ins: put([x or "-" for x in ins[len(cols)]])
    return out, doubts

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a not in ("--second-hand", "--one-r")]
    pre, files = args[0], [load(f) for f in args[1:]]
    with open(pre + ".txt", "w") as o, open(pre + ".doubts.tsv", "w") as q:
        q.write("line\tsign\ttaken\treader 1\treader 2\treader 3\n")
        n = d = 0
        for k in files[0]:
            rs = [f[k] for f in files if k in f]
            toks, ds = merge(rs); n += len(toks); d += len(ds)
            o.write(k + "\t" + " ".join(toks) + "\n")
            for i, t, v in ds: q.write("\t".join([k, str(i), t] + [x or "" for x in v] + [""] * (3 - len(v))) + "\n")
    print(n, "signs,", d, "places where the readers differ")
