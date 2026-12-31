"""Apply key.tsv and key-additions.tsv to a transcription. A sign with no value comes out as [sign]."""
import re
from pathlib import Path

HERE = Path(__file__).parent
SIGN = re.compile(r"^(\.?\d+|[a-zA-Z]|/|\\|-)([+.@e|]?)((?:~v|[`'^v_:])*)(=?)$")

def load_key(*names):
    k = {"base": {}, "mark": {}, "sup": {}, "code": {}}
    for n in names or ("key.tsv", "key-additions.tsv"):
        for l in (HERE / n).read_text(encoding="utf-8").splitlines():
            if l.strip() and l[0] != "#":
                kind, sign, value = l.split("\t")[:3]; k[kind][sign] = value
    return k

def value(t, k):
    """Letters for one sign; '' for a cancelled sign or punctuation; None if the key has no value."""
    if t in ("/", "//") or "~2" in t or "~3" in t: return ""
    if t[0] == "<": return ""
    if t in k["code"]: return k["code"][t]
    if re.match(r"^\d+&$", t): return t[:-1]        # a looped bar: the figure itself
    m = SIGN.match(t)
    if not m: return None
    b, line, above, under = m.groups()
    v = k["base"].get(b + under)
    if v is None: return None
    if ":" in above: v = v[0] + v            # two dots double the consonant
    if line: v += "" if v == "qu" and line == "|" else k["mark"][line]   # q| is qu, not quu
    for x in above.replace("~v", "v").replace(":", ""): v += k["sup"][x]
    return v
