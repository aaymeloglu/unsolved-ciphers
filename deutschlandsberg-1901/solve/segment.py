"""Find the ink blobs in the margin strip. numpy + Pillow. Run from this folder (solve/).
Writes seg/raw_blobs.json and seg/raw_overlay.png."""
import json, sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

src = "../margin.png"
m = Image.open(src).convert("L")
a = np.asarray(m).astype(float)
bg = np.asarray(m.filter(ImageFilter.GaussianBlur(40))).astype(float)
ink = (bg - a) > 40
ink[:46, :] = False          # printed picture edge at the top of the strip
H, W = ink.shape

# connected components, 8-neighbour, union-find over runs
lab = np.zeros((H, W), dtype=np.int32)
parent = [0]
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
nxt = 1
for y in range(H):
    row = ink[y]; x = 0
    while x < W:
        if row[x]:
            x0 = x
            while x < W and row[x]: x += 1
            lbl = 0
            if y > 0:
                seg = lab[y-1, max(0, x0-1):min(W, x+1)]
                for v in np.unique(seg[seg > 0]):
                    r = find(int(v))
                    if lbl == 0: lbl = r
                    elif r != lbl: parent[r] = lbl
            if lbl == 0:
                lbl = nxt; parent.append(nxt); nxt += 1
            lab[y, x0:x] = lbl
        else: x += 1
roots = np.array([find(i) for i in range(nxt)])
lab = roots[lab]
blobs = []
for v in np.unique(lab[lab > 0]):
    ys, xs = np.nonzero(lab == v)
    if len(ys) < 12: continue
    blobs.append(dict(x0=int(xs.min()), x1=int(xs.max()), y0=int(ys.min()), y1=int(ys.max()), n=int(len(ys)),
                      cx=float(xs.mean()), cy=float(ys.mean())))
print(len(blobs), "blobs")
json.dump(blobs, open("seg/raw_blobs.json", "w"))
ov = m.convert("RGB"); d = ImageDraw.Draw(ov)
for b in blobs:
    d.rectangle([b["x0"], b["y0"], b["x1"], b["y1"]], outline=(255, 0, 0) if b["n"] > 150 else (0, 0, 255))
ov.save("seg/raw_overlay.png")
big = [b for b in blobs if b["n"] > 150]
print("big", len(big), "small", len(blobs) - len(big))
import collections
print(sorted(collections.Counter(int(b["cy"] // 20) * 20 for b in big).items()))
