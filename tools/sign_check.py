#!/usr/bin/env python3
"""A person's check of doubted signs: build a local page of crops, then record the answers.

When blind machine readers disagree about a sign, a person can settle many of the cases in a few
minutes, if each one is put in front of them without a candidate reading. Two steps:

    python3 tools/sign_check.py build boxes.json --images decode-private/work --out decode-private/work/check
    python3 tools/sign_check.py record answers.txt places.tsv -o <target>/human.tsv --by "Name" --date 2026-12-09

build   boxes.json is a list of {"id", "page", "box": [x0, y0, x1, y1], "target": [x0, x1], "note"?}
        in page pixels: `box` is the crop (the sign or group with a neighbour each side), `target`
        the horizontal extent of the sign in question, `page` an image file under --images, `note`
        an instruction shown to the checker ("the struck group", "two figures"). It must not hint
        at a reading. The page shows each crop enlarged with a tick under the target, takes one
        answer per place (? for an unreadable sign, empty to skip), keeps them in the browser,
        and makes one block of text to paste back. Nothing is drawn on the ink and no candidate
        is shown. The page embeds the crops, so keep --out somewhere that is not published.

record  answers.txt is that block ("<id> = <reading>  # note" per line; "-" for skipped).
        places.tsv has a header and the columns id, frozen, taken, and optionally edit (1 where
        the reading taken departs from the frozen transcription). It writes one row per place
        with a verdict:
            same     the person's full reading equals the reading taken
            partial  every sign the person could read agrees, at least one is ?
            differs  a legible sign disagrees
            skipped  no answer
            edit     the place is an edit: reported, never counted as settled
        Only `same` should move a word to sure. A reading that differs is evidence to weigh
        against the decode, not a correction to apply: the person may be right.

Finding the boxes is the one step that needs eyes: give an agent the page images and the list of
places (line, position, the transcribed row to count along) and have it look at every crop it makes.
Needs Pillow for build; record is standard library only.
"""
import argparse
import base64
import html
import io
import json
import re
import sys
from pathlib import Path

VERDICTS = ("same", "partial", "differs", "skipped", "edit")

PAGE = """<!doctype html><meta charset="utf-8"><title>__TITLE__</title>
<style>body{font:16px/1.45 -apple-system,sans-serif;max-width:900px;margin:24px auto;padding:0 16px;color:#222}
section{border-top:1px solid #ddd;padding:14px 0}h2{font-size:16px;margin:0 0 8px}
img{max-width:100%;border:1px solid #ccc;display:block}input{font:18px ui-monospace,monospace;padding:6px 8px;width:220px;margin-top:8px}
input.c{width:380px;font-size:14px}.n{margin:6px 0 0;color:#555;font-size:14px}textarea{width:100%;height:150px;font:13px ui-monospace,monospace}
button{font-size:16px;padding:8px 14px;margin:12px 0}</style>
<h1>__TITLE__</h1>
<p>Each picture shows one sign or group with its neighbours. The tick underneath marks the one to read. Type what you see there and nothing else. Use <b>?</b> for a sign you cannot read (for example 5?3), and leave the box empty to skip. If a sign has been corrected by another written over or above it, type the corrected one and say so in the note. Answers are kept in this browser as you go.</p>
__ITEMS__
<button id="b">Make the answer block</button><textarea id="o" readonly></textarea>
<script>
const K=__KEY__,S=JSON.parse(localStorage.getItem(K)||'{}');
const secs=[...document.querySelectorAll('section')];
secs.forEach(s=>{const [a,c]=s.querySelectorAll('input');const id=a.dataset.id;a.value=(S[id]||[])[0]||'';c.value=(S[id]||[])[1]||'';
 const sv=()=>{S[id]=[a.value.trim(),c.value.trim()];localStorage.setItem(K,JSON.stringify(S))};a.oninput=sv;c.oninput=sv});
document.getElementById('b').onclick=()=>{const o=document.getElementById('o');
 o.value=secs.map(s=>{const [a,c]=s.querySelectorAll('input');return a.dataset.id+' = '+(a.value.trim()||'-')+(c.value.trim()?'  # '+c.value.trim():'')}).join('\\n');o.select();navigator.clipboard&&navigator.clipboard.writeText(o.value)};
</script>
"""


def crop(page, box, target, scale=3, strip=36):
    """The enlarged crop with a tick in a strip added below it, under the target's extent."""
    from PIL import Image, ImageDraw

    x0, y0, x1, y1 = box
    if not (0 <= x0 < x1 <= page.width and 0 <= y0 < y1 <= page.height):
        raise ValueError(f"box {box} is outside the page")
    if not x0 <= target[0] < target[1] <= x1:
        raise ValueError(f"target {target} is outside box {box}")
    c = page.crop(box)
    c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS)
    out = Image.new("RGB", (c.width, c.height + strip), (245, 245, 245))
    out.paste(c, (0, 0))
    a, b = (target[0] - x0) * scale, (target[1] - x0) * scale
    d, y = ImageDraw.Draw(out), c.height + strip // 2
    d.line([(a, y), (b, y)], fill=(214, 0, 110), width=4)
    for x in (a, b):
        d.line([(x, y - 8), (x, y)], fill=(214, 0, 110), width=4)
    return out


def build(boxes, images, out, title="Sign check"):
    from PIL import Image

    out.mkdir(parents=True, exist_ok=True)
    pages, items, seen = {}, [], set()
    for n, b in enumerate(boxes, 1):
        if b["id"] in seen or "=" in b["id"] or "#" in b["id"]:
            raise ValueError(f"id {b['id']!r} is repeated or holds = or #")
        seen.add(b["id"])
        if b["page"] not in pages:
            pages[b["page"]] = Image.open(images / b["page"]).convert("RGB")
        try:
            im = crop(pages[b["page"]], b["box"], b["target"])
        except ValueError as e:
            raise ValueError(f"{b['id']}: {e}") from None
        buf = io.BytesIO()
        im.save(buf, "PNG")
        im.save(out / f"{n:02d}.png")
        items.append(
            f'<section><h2>{n:02d}</h2><img src="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}" alt="">'
            f'<p class="n">{html.escape(b.get("note", ""))}</p>'
            f'<input data-id="{html.escape(b["id"])}" autocomplete="off" placeholder="what you see, ? if unreadable"> '
            f'<input class="c" placeholder="note (optional)"></section>')
    page = (PAGE.replace("__TITLE__", html.escape(title)).replace("__ITEMS__", "\n".join(items))
            .replace("__KEY__", json.dumps("sign-check:" + title + ":" + ",".join(sorted(seen))[:200])))
    (out / "index.html").write_text(page)
    return out / "index.html"


def parse_answers(text):
    """{id: (reading, note)} from the pasted block; '-' or nothing is a skip (reading '')."""
    got = {}
    for l in text.splitlines():
        if not l.strip():
            continue
        m = re.match(r"\s*(.+?)\s*=\s*([^#]*?)\s*(?:#\s*(.*))?$", l)
        if not m:
            raise ValueError(f"not an answer line: {l!r}")
        ident, reading, note = m.group(1), m.group(2), (m.group(3) or "").strip()
        if ident in got:
            raise ValueError(f"{ident} answered twice")
        got[ident] = ("" if reading == "-" else reading, note)
    return got


def verdict(person, taken, edit=False):
    if edit:
        return "edit"
    if not person:
        return "skipped"
    if person == taken:
        return "same"
    if len(person) == len(taken) and "?" in person and all(a == "?" or a == b for a, b in zip(person, taken)):
        return "partial"
    return "differs"


def record(answers, places):
    """Rows (id, frozen, taken, person, verdict, note) in the order of places."""
    ids = {p["id"] for p in places}
    unknown = sorted(set(answers) - ids)
    if unknown:
        raise ValueError(f"answers for places that are not in the list: {', '.join(unknown)}")
    rows = []
    for p in places:
        person, note = answers.get(p["id"], ("", ""))
        rows.append((p["id"], p["frozen"], p["taken"], person or "-",
                     verdict(person, p["taken"], p.get("edit", "") in ("1", "yes", "true")), note))
    return rows


def read_places(path):
    lines = [l for l in Path(path).read_text().splitlines() if l.strip() and not l.startswith("#")]
    head = lines[0].split("\t")
    if not {"id", "frozen", "taken"} <= set(head):
        raise ValueError("places.tsv needs the columns id, frozen, taken")
    return [dict(zip(head, l.split("\t"))) for l in lines[1:]]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("boxes")
    b.add_argument("--images", required=True)
    b.add_argument("--out", required=True)
    b.add_argument("--title", default="Sign check")
    r = sub.add_parser("record")
    r.add_argument("answers")
    r.add_argument("places")
    r.add_argument("-o", "--out", required=True)
    r.add_argument("--by", required=True, help="who read them")
    r.add_argument("--date", required=True)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "build":
            page = build(json.loads(Path(a.boxes).read_text()), Path(a.images), Path(a.out), a.title)
            print(page)
        else:
            rows = record(parse_answers(Path(a.answers).read_text()), read_places(a.places))
            head = (f"# A person's reading of {len(rows)} doubted places ({a.by}, {a.date}), from crops that showed each place\n"
                    "# with its neighbours and no candidate reading. ? = a sign the person could not read; - = skipped.\n"
                    "# taken = the reading the decode uses. Only `same` settles a place.\n"
                    "id\tfrozen\ttaken\tperson\tverdict\tnote\n")
            Path(a.out).write_text(head + "".join("\t".join(x) + "\n" for x in rows))
            for v in VERDICTS:
                n = sum(x[4] == v for x in rows)
                if n:
                    print(f"{v}\t{n}")
            for x in rows:
                if x[4] == "differs":
                    print(f"differs: {x[0]}  taken {x[2]}  person {x[3]}")
    except (ValueError, OSError, KeyError) as e:
        sys.exit(f"sign_check: {e}")


if __name__ == "__main__":
    main()
