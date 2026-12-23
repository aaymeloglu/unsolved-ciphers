"""Apply key.tsv to transcription.txt, compare with decryption.txt, and count the words of reading.md.

    uv run python tamez-1920/verify.py
"""
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    return [l.split("\t") for l in (HERE / name).read_text().splitlines() if l and l[0] != "#"]


KEY = dict(rows("key.tsv"))
assert len(KEY) == len(set(KEY.values())) == 26

decoded = [" ".join("".join(KEY.get(c, "?") for c in g) for g in r[-1].split()) for r in rows("transcription.txt")]
assert decoded == [r[-1] for r in rows("decryption.txt")], "decryption.txt is not the key's output"

# The words of the reading, in cipher passages only, must be the key's letters in order.
# A probable word [?word] may differ from them, and is counted as a hole.
passages = re.findall("⟦(.*?)⟧", (HERE / "reading.md").read_text())[:2]
words = re.findall(r"\[\?[^\]]+\]|[^\W\d_]+", " ".join(passages))
letters, at, probable = "".join(decoded).replace(" ", ""), 0, 0
for word in words:
    plain = unicodedata.normalize("NFD", word.strip("[?]")).encode("ascii", "ignore").decode().upper()
    given, at = letters[at:at + len(plain)], at + len(plain)
    if word[0] == "[":
        probable += 1
        print(f"probable: {plain}, key gives {given}")
    else:
        assert given == plain, (word, given)
assert at == len(letters)
sure = len(words) - probable
print(f"{sure} of {len(words)} cipher words sure ({100 * sure / len(words):.1f}%), {probable} probable")
assert (sure, len(words)) == (18, 22)
