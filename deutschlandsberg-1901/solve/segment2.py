"""Group blobs into lines (fitted slanting baselines) and signs (column runs per line).
Writes seg/signs.json and seg/line{1..4}_*.png overlays with sign numbers."""
import json
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont

m = Image.open("../margin.png").convert("L")
a = np.asarray(m).astype(float)
bg = np.asarray(m.filter(ImageFilter.GaussianBlur(40))).astype(float)
ink = (bg - a) > 30
ink[:46, :] = False
H, W = ink.shape
blobs = json.load(open("seg/raw_blobs.json"))
big = [b for b in blobs if b["n"] > 150 and b["cy"] > 60]
# fit four lines y = a + b x
models = [(153.0, 0.0), (290.0, 0.0), (410.0, 0.0), (503.0, 0.0)]
for it in range(12):
    groups = [[] for _ in models]
    for b in big:
        k = min(range(4), key=lambda k: abs(b["cy"] - (models[k][0] + models[k][1] * b["cx"])))
        groups[k].append(b)
    new = []
    for k, g in enumerate(groups):
        x = np.array([b["cx"] for b in g]); y = np.array([b["cy"] for b in g])
        bb, aa = np.polyfit(x, y, 1)
        new.append((float(aa), float(bb)))
    models = new
print("line models", [(round(a_, 1), round(b_ * 1000, 2)) for a_, b_ in models], [len(g) for g in groups])
GAP = 7            # columns of no ink that end a sign
signs = []
for k, (aa, bb) in enumerate(models):
    # band mask: rows within half the distance to the neighbouring lines
    xs = np.arange(W); yc = aa + bb * xs
    up = (models[k-1][0] + models[k-1][1] * xs + yc) / 2 if k > 0 else yc - 75
    dn = (models[k+1][0] + models[k+1][1] * xs + yc) / 2 if k < 3 else yc + 70
    col = np.zeros(W, dtype=int); top = np.full(W, 10**6); bot = np.full(W, -1)
    for x in range(W):
        y0, y1 = int(max(46, up[x])), int(min(H, dn[x]))
        c = ink[y0:y1, x]
        col[x] = c.sum()
        if col[x]:
            ys = np.nonzero(c)[0]; top[x] = y0 + ys.min(); bot[x] = y0 + ys.max()
    x = 0; runs = []
    while x < W:
        if col[x] > 0:
            x0 = x; last = x
            while x < W and (col[x] > 0 or x - last <= GAP):
                if col[x] > 0: last = x
                x += 1
            runs.append((x0, last))
        else: x += 1
    for (x0, x1) in runs:
        n = int(col[x0:x1+1].sum())
        if n < 60: continue
        signs.append(dict(line=k+1, x0=x0, x1=x1, y0=int(top[x0:x1+1].min()), y1=int(bot[x0:x1+1].max()), n=n))
for k in range(1, 5):
    L = [s for s in signs if s["line"] == k]
    for i, s in enumerate(L):
        s["i"] = i + 1; s["gap"] = s["x0"] - L[i-1]["x1"] if i else None
    print("line", k, len(L), "signs; widths", [s["x1"] - s["x0"] for s in L])
    print("   gaps", [s["gap"] for s in L[1:]])
json.dump(dict(models=models, signs=signs), open("seg/signs.json", "w"), indent=0)
ov = m.convert("RGB").resize((W * 2, H * 2), Image.LANCZOS); d = ImageDraw.Draw(ov)
try: font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
except Exception: font = ImageFont.load_default()
for s in signs:
    d.rectangle([s["x0"]*2-2, s["y0"]*2-2, s["x1"]*2+2, s["y1"]*2+2], outline=(255, 0, 0))
    d.text((s["x0"]*2, s["y0"]*2 - 22), f'{s["line"]}.{s["i"]}', fill=(0, 0, 255), font=font)
ov.save("seg/overlay2.png")
for j, (x0, x1) in enumerate([(0, 950), (850, 1800), (1700, 2650), (2550, 3500), (3300, 3700)]):
    ov.crop((x0*2, 80, x1*2, H*2)).save(f"seg/ov_{j+1}.png")
