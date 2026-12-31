"""Check the readings in this folder: python3 mendoza-1582/verify.py [--write]

The cipher is that of 1581, so the key is ../mendoza-1581/key.tsv and key-additions.tsv with the few values in key-additions.tsv here.
For every letter folder: transcription.txt is the frozen text (SHA-256 below); the letters of words.txt are exactly what
the key gives; the counts in counts.json are the ones the marks in words.txt give.
Marks: ? a hole, ^ a word that reads only with another blind reader's sign (doubts.tsv) and counts as a hole.
"""
import hashlib, importlib.util, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "mendoza-1581"))
import decode
spec = importlib.util.spec_from_file_location("verify1581", HERE.parent / "mendoza-1581" / "verify.py")
v1581 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v1581)

FROZEN = {
    "1416-002": "593d44fbd90e50fc0b882805a230154de2e5e5779e090b1938b49afaea98f5ac",
    "1416-005": "280a92ffaf72f77a831a7e462bd34f5b7668df83a4a8530517b43a9b5d62924f",
    "1416-008": "b3177471a499e73e2f17dbb932571a9989769e29aeaab0254151a529bc7fbfab",
    "1416-011": "f5e0d0dc003a6703cbe53af73b2134a55223723b07e5d842f434d71d8767895b",
    "1416-013": "5ff4958628174ec5e62a1d889e4f81f0cc1decf82c2157a10ab0523ecb644c1a",
    "1416-015": "0d0d831a54b09225e6266ea696c8b72de7a75b56097e1da4edb2980169fb1aed",
    "1416-017": "30226ad115f1e988e24da02b68922e2f74b946915123ac759e761bcb62515a5c",
    "1416-018": "502973187212a63187908bb1c28782f48fdf1342a12e394932a4f3c884c2f31e",
    "1416-022": "f229116a1794c0885fa21b9a8aa9d93bf09320aad226454a39afd7e1bd7d6cd9",
    "1416-037": "b7c7035fb1322f3fa41df3badb4b9356dd295cc0c3502ad1fd1efb0efb50ebb5",
    "1416-043": "fced4bc114d80195e85e577d2310469189f34a0d2543940e95f290aa268bd178",
    "1416-045": "f52f8d5424c5c7030fe80e1e8a002f889352d6f68dd8ec9483df213e536c1734",
    "1416-049": "8262b23e09df1490ccbd00586a3338079c3d70d76c0f6466d746238a1d3124e6",
    "1416-053": "621a88a7c53bc29b0aaee12f34f3a11d8d5c1ccbbf085186527f7aac27db2eec",
    "1416-058": "f73b4adb8a028c9c8bbf23285fddbd1f07acfcaedf19c47f5caef15a8633a9dc",
    "1416-062": "20a01d5d415c07bae9f7cc2e3445b8c67d92ccf16fa112fe226c67532b7a4554",
    "1416-068": "9c5c1eca4b2ec90b0f26c8355032361053ad7762f2bfa862365cf8a7ffd445c6",
    "1416-071": "d3f17425dcee11f9dc85e75f8926206ba1f67f85c1957464d8fb25a2443e9fd1",
    "1416-073": "11e0de9a698a9257a909e519e0139cf0369d87778304f518da7d32457cf6761a",
    "1416-079": "0f5c2e605d2cde1db308ca1ef2630ae7d4a42212d8d1fcd683853b113da02ef2",
    "1416-080": "80d04053ec8523356b6951fbf579c88202bbecc407000453e5d02fe255265bf1",
    "1416-081": "f170eba455e85e735bc257fee02de447200df4eb1d4ac03823df38a7d4e6ca9f",
    "1416-084": "1b7e2c3d647709dff4670d1ce8a2c17f941887b8731be6cea044b7a9514cf343",
    "1416-086": "1d03a3d4819921b119038fa62be08af2f06149d333d4e5849a1bbe3ad37b5c98",
    "1416-088": "f8058b40b1d59d4183016736e8aac30194192b63c7d0e5c29c770dc6c4288858",
    "1416-091": "10c4b260ef67e03e6598ab2166c9e7b8ac890aa9061f96d808168207bf444dc9",
}

if __name__ == "__main__":
    key, out = decode.load_key("key.tsv", "key-additions.tsv", HERE / "key-additions.tsv"), {}
    for name, sha in FROZEN.items():
        d = HERE / name
        if hashlib.sha256((d / "transcription.txt").read_bytes()).hexdigest() != sha: sys.exit(f"{name}: not the frozen transcription")
        out[name] = v1581.check(d, key)
    text = json.dumps(out, indent=1) + "\n"
    if "--write" in sys.argv: (HERE / "counts.json").write_text(text)
    elif (HERE / "counts.json").read_text() != text: sys.exit("counts.json is stale; run with --write")
    print(text, end="")
