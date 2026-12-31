"""Check the readings in this folder: python3 mendoza-1581/verify.py [--write]

For every letter folder: transcription.txt is the frozen text (SHA-256 below); the letters of words.txt are exactly what
key.tsv and key-additions.tsv give; the counts in counts.json are the ones the marks in words.txt give.
Marks: ? a hole, ^ a word that reads only with another blind reader's sign (doubts.tsv) and counts as a hole.
"""
import hashlib, json, sys
from decode import HERE, load_key, value

FROZEN = {
    "1414-004": "b83e687edf967a7844201dae20b60f0835e48f937b1c2eacd08739319c7387c5",
    "1414-054": "07cf74fed7ef2147a4e60e7f7888335d43ba0e3475c5fe45b12319bddbfa4794",
    "1414-093": "4cd6fcd4b4f695dde35aeb9a91ed64a3dcc8b55bc62dd00c904099b01fff11fb",
}

def signs(d):
    for l in (d / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l:
            k, b = l.split("\t", 1)
            for n, t in enumerate(b.split(), 1): yield k, n, t

def check(d, key):
    stream, at, n = "", [], 0
    for k, i, t in signs(d):
        v = value(t, key)
        if t[0] != "<" and t not in ("/", "//"): n += 1
        v = "_" if v is None else v
        at.append((len(stream), k, i, t)); stream += v
    words = [w for l in (d / "words.txt").read_text(encoding="utf-8").splitlines() if l[:1] != "#" for w in l.split()]
    joined = "".join(w.lstrip("?^") for w in words)
    if joined != stream:
        i = next((i for i, (a, b) in enumerate(zip(joined, stream)) if a != b), min(len(joined), len(stream)))
        where = [a for a in at if a[0] <= i][-1]
        sys.exit(f"{d.name}: words.txt differs at {where[1:]}: words {joined[max(0,i-20):i+20]!r}, key gives {stream[max(0,i-20):i+20]!r}")
    size = lambda ws: sum(2 if w == "V.Md." else 1 for w in ws)  # code 145* is two words, Vuestra Magestad
    if any("_" in w and w[0] != "?" for w in words): sys.exit(f"{d.name}: a word with an unread sign is not marked ?")
    second = sum(w[0] == "^" for w in words); holes = second + sum(w[0] == "?" for w in words)
    return {"signs": n, "cipher_words": size(words), "holes": holes, "read": size(words) - holes,
            "read_share": round((size(words) - holes) / size(words), 4), "holes_that_read_with_another_readers_sign": second}

if __name__ == "__main__":
    key, out = load_key(), {}
    for name, sha in FROZEN.items():
        d = HERE / name
        if hashlib.sha256((d / "transcription.txt").read_bytes()).hexdigest() != sha: sys.exit(f"{name}: not the frozen transcription")
        out[name] = check(d, key)
    text = json.dumps(out, indent=1) + "\n"
    if "--write" in sys.argv: (HERE / "counts.json").write_text(text)
    elif (HERE / "counts.json").read_text() != text: sys.exit("counts.json is stale; run with --write")
    print(text, end="")
