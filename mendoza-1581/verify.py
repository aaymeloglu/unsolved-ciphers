"""Check the readings in this folder: python3 mendoza-1581/verify.py [--write]

For every letter folder: transcription.txt is the frozen text (SHA-256 below); the letters of words.txt are exactly what
key.tsv and key-additions.tsv give; the counts in counts.json are the ones the marks in words.txt give.
Marks: ? a hole, ^ a word that reads only with another blind reader's sign (doubts.tsv) and counts as a hole.
"""
import hashlib, json, sys
from decode import HERE, load_key, value

FROZEN = {
    "1414-004": "b83e687edf967a7844201dae20b60f0835e48f937b1c2eacd08739319c7387c5",
    "1414-016": "c169f7ec62d2d86fde8e531d7008335f3e0507d176998a6532857622c2c2642f",
    "1414-022": "321d71697edef4c842f195749ef37e05195b43b7dbe1410649b9cf231c90cfe3",
    "1414-026": "8e0a7758adf87f65273e2c50a65c848bc8275334f335ac8b6b2e611f0d397f06",
    "1414-032": "1a13d368551e5ed0b98323e7e9a904e8dad24a42983262789f1506945bc783d4",
    "1414-038": "a2262115a11d4a0f6ab6babff2c09ec7bd37904e02cf5c62f4a7137c86c8f774",
    "1414-040": "ea012866fe416a33e8aef98ae263eb7fd7bb714e96edc98987ab175cb9ffb004",
    "1414-043": "618a6dd288c6fe79e945318df66c8f816e9f301007a922d37dba6a7bb11b8a44",
    "1414-046": "ab731bc8ecb62555503aa8f3aa97dcd66d9979686297bded8b74d9d976e97a80",
    "1414-049": "dce7e8bb219f5835b05fdceed00d5977560680d69473974225a8416b7e1317e2",
    "1414-051": "ac6c4a74a6cfc7229c6e776b3b3e3948b7f7e005d78e943aa930db8b018afc3c",
    "1414-053": "e6afdadc1dfb37c255159015818b5e7db3b5eccd88b361c3ef1472a42128ead0",
    "1414-054": "07cf74fed7ef2147a4e60e7f7888335d43ba0e3475c5fe45b12319bddbfa4794",
    "1414-057": "7fdc7a10cbef3332b39443ff26873a7eb4fa6be3206b4ddbf46799344e9e8002",
    "1414-060": "a000de7aecdcb9c08a9ad67eaa24940f828286b649560194c3986c177d0476cd",
    "1414-063": "8156c77f899a0cbca9f2f980a607fe4c7de431fd05b087c62ba7166d55d59033",
    "1414-067": "bf323fc0af849972f02dc620b988c702e79f3c03d035534615314a9a9aafd4c8",
    "1414-071": "17ce122647757c5eb9a5d9ad6dd92896a76325bc7c083aa50407ba1c78b7595b",
    "1414-074": "e98c0e5969af6ba47031609ac6f1c7e75cc6427d66c185113ac0910b7138fef9",
    "1414-076": "70e649de50b5bdb015fcd5e998be08e7617dfce169a4d3bea6e7c8f6c2f9dd72",
    "1414-078": "41a28a8e067a34a0744506f08614a0c64b4e5709624cc307446dc0f068ea7e16",
    "1414-085": "3a1af82951d83a4995aacd77fee060baf70ffb9cd96bc8eaeedb774f8956124a",
    "1414-089": "7255fbc7cac4de412ae4fe8a77c1a1bebfed82dcb583eab56a756e35be2fbf26",
    "1414-093": "4cd6fcd4b4f695dde35aeb9a91ed64a3dcc8b55bc62dd00c904099b01fff11fb",
    "1414-095": "e28f76c92bea4b742a4fc88606614750d51a01e22977b2caa44b651417803479",
    "1414-099": "9e0a826db5bc91d164cb6251f8e64494ffb4a9eec29e78ea1ffe5ee596b728e2",
    "1414-107": "fbc3fd768cb2113f21932e0668cce38ba1e5be01c8b7647e8adeeadc3149477e",
    "1414-109": "f6950ac3f97ecb76320c635e411b4e26a06e54131f1f8a2d219b51ad0e1c6058",
    "1414-111": "4d2508b88f083fdd69fa0a2e1d4a5df70cfb8b92b1ddce2f546a61c14dda037e",
    "1414-115": "fee9d876357bff8b748eb25ba60ced3160fa497a37dfc4a11c4f8a0727aec18b",
    "1414-117": "4e43b37c3951613b9f30a94c829b0d142413b598492c84759562a9f904bee3af",
    "1414-123": "144d6dc795e2d93189ced8c2454c8b1ef540a10b35e135825ab1c36e367054ce",
    "1414-146": "aef6f257fa98ae5b9e85b2c201bab03f91d151554f3fd9cdada2d4436e836e1d",
    "1414-151": "8aa2f881c6b18b52bc7cc865aa33dc0064fc2f723780990f04d0d9d53d5cec11",
    "1414-153": "f54e647f182777edbd83e81b3c6d86872b0e11bf6f9099bcc10de62c5b580438",
    "1414-161": "383a9eed53c7ce12adf7ae35db4c52704e00134c7005c1fed31f6a8b214084d0",
    "1414-163": "8308935fb01d72e5775673382095df9afe2ddfcbf6ddf3ad352834ba134f7611",
    "1414-165": "d7e791d73000fd5fbb40c3fe8af1ad50da9e3e1b782d7786f4f88f9afc4a1afe",
    "1414-167": "69e28ee60e10a3fd559eeb0e432c25a2c058025c9f932f85af2171c198d96d64",
    "1414-168": "9144498b4d2d9bb0f24540960aa08a934d6fb6eb4f922213f2592a8ae6303ffc",
    "1414-176": "ee9f43fe5453b5381bcd890763abf7e23ac96d3be1a3e3c668fce06629753c40",
    "1414-177": "9a59eb20d7f207967cdbd2d760964e016aa796a06c209b194801d23605d68a6e",
    "1414-240": "717c58270d99bd5b5b9db4ea2100e5259bbaa868c4cb3784744153aeda1d5450",
    "1414-242": "b0ab721f74ee4e49ab020ee1bc0cff4c52dc06c6a375149c6258669cfbc72c82",
}

def signs(d):
    for l in (d / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l:
            k, b = l.split("\t", 1)
            for n, t in enumerate(b.split(), 1): yield k, n, t

def check(d, key):
    stream, at, n = "", [], 0
    for k, i, t in signs(d):
        v = value(t, key); v = v and v.replace(" ", "")
        if t[0] != "<" and t not in ("/", "//"): n += 1
        v = "_" if v is None else v
        at.append((len(stream), k, i, t)); stream += v
    words = [w for l in (d / "words.txt").read_text(encoding="utf-8").splitlines() if l[:1] != "#" for w in l.split()]
    joined = "".join(w.lstrip("?^") for w in words)
    if joined != stream:
        i = next((i for i, (a, b) in enumerate(zip(joined, stream)) if a != b), min(len(joined), len(stream)))
        where = [a for a in at if a[0] <= i][-1]
        sys.exit(f"{d.name}: words.txt differs at {where[1:]}: words {joined[max(0,i-20):i+20]!r}, key gives {stream[max(0,i-20):i+20]!r}")
    size = lambda ws: sum(2 if w in ("V.Md.", "susantidad") else 1 for w in ws)  # codes 145* and 107* are two words
    if any("_" in w and w[0] not in "?^" for w in words): sys.exit(f"{d.name}: a word with an unread sign is not marked")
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
