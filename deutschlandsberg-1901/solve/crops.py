"""Numbered cut-outs of every sign from solve/seg/signs.json, as contact sheets in crops/.
Run from the target folder: python3 solve/crops.py"""
import json
from PIL import Image, ImageDraw, ImageFont
m = Image.open("margin.png").convert("L")
S = json.load(open("solve/seg/signs.json"))["signs"]
out = []
for s in S:
    if (s["line"], s["i"]) == (1, 7):          # one blob holding more than one sign: two overlapping crops
        out.append(dict(s, x0=s["x0"], x1=s["x0"] + 52, note="a"))
        out.append(dict(s, x0=s["x0"] + 30, x1=s["x1"], note="b"))
    else:
        out.append(dict(s, note=""))
ids = []
font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 26)
Z = 5; PAD = 14; CELL_W, CELL_H = 420, 470
for line in range(1, 5):
    L = [s for s in out if s["line"] == line]
    per = 6
    rows = (len(L) + per - 1) // per
    sheets = []
    for start in range(0, len(L), 18):
        chunk = L[start:start + 18]
        r = (len(chunk) + per - 1) // per
        sheet = Image.new("L", (CELL_W * per, CELL_H * r), 255); d = ImageDraw.Draw(sheet)
        for j, s in enumerate(chunk):
            sid = f'{s["line"]}.{s["i"]:02d}{s["note"]}'
            ids.append(sid)
            cy = (s["y0"] + s["y1"]) // 2
            y0 = max(46, min(s["y0"], cy - 34) - PAD); y1 = min(m.height, max(s["y1"], cy + 34) + PAD)
            x0 = max(0, s["x0"] - PAD); x1 = min(m.width, s["x1"] + PAD)
            c = m.crop((x0, y0, x1, y1)); c = c.resize((c.width * Z, c.height * Z), Image.LANCZOS)
            if c.width > CELL_W - 20 or c.height > CELL_H - 60:
                f = min((CELL_W - 20) / c.width, (CELL_H - 60) / c.height)
                c = c.resize((int(c.width * f), int(c.height * f)), Image.LANCZOS)
            ox = (j % per) * CELL_W; oy = (j // per) * CELL_H
            sheet.paste(c, (ox + 10, oy + 46))
            d.text((ox + 10, oy + 8), sid, fill=0, font=font)
            d.rectangle([ox, oy, ox + CELL_W - 1, oy + CELL_H - 1], outline=160)
        name = f"crops/L{line}_{start // 18 + 1}.png"; sheet.save(name); sheets.append(name)
    print(line, len(L), sheets)
open("crops/ids.txt", "w").write("\n".join(ids) + "\n")
print(len(ids), "crops")
