"""Check the readings in this folder: python3 mendoza-1580/verify.py [--write]

The cipher is that of 1581, so the key is ../mendoza-1581/key.tsv and key-additions.tsv with ../mendoza-1582/key-additions.tsv. Nothing is added here.
For every letter folder: transcription.txt is the frozen text (SHA-256 below); the letters of words.txt are exactly what
the key gives; the counts in counts.json are the ones the marks in words.txt give.
Mark: ? a hole.
"""
import hashlib, importlib.util, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "mendoza-1581"))
import decode
spec = importlib.util.spec_from_file_location("verify1581", HERE.parent / "mendoza-1581" / "verify.py")
v1581 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v1581)

FROZEN = {
    "1413-108": "ca637a8a1c7e25c90058cb24c8c328622c3653b52717011bac7a1f3e7778091a",
    "1413-110": "ab968b5d9c0f13fbe25f75b8c55e12fb78c1fcad469d3099122cc80226ec123f",
    "1413-117": "878bcc5a94e9145b296830d159b03d4a50bc9c49118103e4483fe93c83bc2192",
    "1413-119": "91730b313f91af9149136ee85b26da8cb74a99343ae88d7c4eca49ca0270134c",
    "1413-123": "2cb1d613bc33bab5976879be5de7697d7cba57a77feab62d28967409619653db",
    "1413-125": "c6cf4dcef40e0aa1b26b7e4991971f2640c78909d47cce75acb40ec11f84f84f",
    "1413-127": "20a750f9e98df3b9216bcb9875196434b064771f9e55a2cd9330cc8278c802a7",
    "1413-129": "551c44b22fc5e6959737dc212d7f64f70fb657a6942f11c7ff28f8d56721d24a",
    "1413-131": "a7784bb983a17c3e7aa754d3af6147060bcc9f47dd463afaed5ce9c2bb14a5a7",
    "1413-134": "dc7a9acb30164e32487d11ba3d9065baeb547e005cc1a1f29915db35e3a93cf4",
    "1413-136": "037c12bb3c99f086b2507822de371085da2e09d29912c0563979277295247c38",
    "1413-138": "00780f365373f66ea6f84d50694b7128f5b68726b81147d7240c9fe256213935",
    "1413-140": "7b77b0b99fc3b3e18fcdeab185f81158f05423526478a08f2e5af36520acc885",
    "1413-141": "1359ce95b2befc0648d65c3ae40232e1b1b373c8dad2912cde6e9c3782ee4ed7",
    "1413-144": "38a7cbb47f34d9c2d5205ff755c272badb725e2c577f603ae1eaa695dc49a201",
    "1413-150": "54c9db56ef16e1d5f7147dd361473092efa5aeaa2b6c7f81e2a1688501e8da0d",
    "1413-157": "db4d943f2c9b46ae4dc74303e2fbeb2784a875dbc398dd3cf7bb665272e6582f",
    "1413-159": "fbbcc275aef5ffeff558f0a29dcea7404d3fa5bdd8c0984fc476cdc64d0e4b4f",
    "1413-162": "81844289ab761f285c2b4c9fd1f7463a0923a0462334afbce96b3f11a9fad5fb",
    "1413-164": "0e448b2ea00c827e3a158065f27b0ac0ed270c4c9a5383f2241056c33dd62a09",
    "1413-171": "973986e54d741640ab96905d1d8852c38680eefadd555d1376841e6f1c05271f",
    "1413-172": "ff5c08e6df5c1433bbbf40c3b2a1a40e4e6e45721d6134ade3d1216097e87024",
    "1413-173": "311fee0f46a4247bad462ad2ab7dbb22ffc8f9cc8e8fc42c3f727c8918ff3bb7",
    "1413-185": "0a66bfc726f44fdb0e409e49eea5e4715b8e1ef4f022b9b9d50f50bff0c41d84",
    "1413-187": "94836292be85fae5574b99ee1455a4c64b6634ea0096d2cdf67ed5ee53b1531c",
    "1413-235": "a7282936b4e0c32541334800681654a3e3c46bb5ff24c7ef789bb01d89a82606",
    "1413-237": "f2e7afd7c7ae68b72fe7b5352339ce8c15c6ff2870e8bf946bec8de08ebdabe3",
    "1413-239": "679116da6015f043439739f44c703eccc926f3cf9219628d460f122c40a40a00",
}

if __name__ == "__main__":
    key, out = decode.load_key("key.tsv", "key-additions.tsv", HERE.parent / "mendoza-1582" / "key-additions.tsv"), {}
    for name, sha in FROZEN.items():
        d = HERE / name
        if hashlib.sha256((d / "transcription.txt").read_bytes()).hexdigest() != sha: sys.exit(f"{name}: not the frozen transcription")
        out[name] = v1581.check(d, key)
    text = json.dumps(out, indent=1) + "\n"
    if "--write" in sys.argv: (HERE / "counts.json").write_text(text)
    elif (HERE / "counts.json").read_text() != text: sys.exit("counts.json is stale; run with --write")
    print(text, end="")
