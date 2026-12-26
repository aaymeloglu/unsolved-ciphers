#!/usr/bin/env python3
"""Record what Cyphersolver already holds for each DECODE, PARES and BNE record in this sweep.

    git -C ../cyphersolver fetch origin main
    uv run python catalogue/upstream_status.py ../cyphersolver > catalogue/upstream-status.tsv

Reads `origin/main` of a local dbourdeau/cyphersolver checkout (never the working tree) and writes
one line per record of ours that it covers. States, strongest first:
  read       a document is complete in docs/message-audit.csv, or marked read in its profile
  part       read in part
  covered    a target folder or a DECODE decryption file exists, extent not stated
  no-target  Cyphersolver found no unread cipher in it (already in print, a key, nulls only)
  not-read   tried there without a reading
  listed     only in catalogue.json or research/leads.json: nobody has read it, but check for a claim
The rank_*.py scripts drop every state except `listed`, which they show beside the record. A PARES
bundle of several documents is never dropped: one letter read does not settle the others.
"""
import csv
import io
import json
import re
import subprocess
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORDER = ["read", "part", "covered", "no-target", "not-read", "listed"]
SOLVED = ("read ", "key recovered")
NOBLEZA = r"SANTA CRUZ|OSUNA|FRIAS|ESCALONA|TORENO"


def decode_ids(text):
    return {("DECODE", a or b) for a, b in re.findall(r"\bR(\d{2,5})\b|RecordsView/(\d{2,5})\b", text)}


def decode_ranges(text):
    """Records inside a short run such as "R985-R998". Longer runs in a title are not one series."""
    out = set()
    for a, b in re.findall(r"\bR(\d{2,5})\s?[-–]\s?R?(\d{2,5})\b", text):
        if 0 < int(b) - int(a) <= 25:
            out |= {("DECODE", str(n)) for n in range(int(a), int(b) + 1)}
    return out


def span(a, b):
    a, b = int(a), int(b or a)
    return range(a, b + 1) if a <= b <= a + 60 else range(a, a + 1)


def pares_keys(text):
    """Every (series, box, number) a shelfmark names, in PARES's own form or in prose."""
    out = set()
    for box, a, b in re.findall(r"EST,LEG,(\d+),(\d+)(?:-(\d+))?", text):
        out |= {("EST", box, n) for n in span(a, b)}
    prose = r"(?:AGS|Simancas)[ ,(]+(?:Secretar[ií]a de )?Estado,? (?:[Ll]eg(?:ajo|\.)? ?)?(\d{3,4}),? ?(?:nos?\.|docs?\.)? ?((?:\d+(?:-\d+)?(?:, | and )?)+)"
    for box, nums in re.findall(prose, text):
        for a, b in re.findall(r"(\d+)(?:-(\d+))?", nums):
            out |= {("EST", box, n) for n in span(a, b)}
    for box, a in re.findall(r"(?i:Estado)[ ,]+(\d+[A-Z]?)[ ,]+N\.(\d+)", text):
        out.add(("ESTADO", box, int(a)))
    # A Patronato Real document may hold many pieces, so the piece number is part of the key.
    for box, a, piece in re.findall(r"PTR,LEG,(\d+),(?:DOC\.)?(\d+)(?:,(\d+))?", text):
        out.add(("PTR", box, int(a), int(piece or 0)))
    for house, box, a, b in re.findall(rf"({NOBLEZA}),\s?((?:C|CT|CP)\.\d+),\s?D\.(\d+)(?:-(\d+))?", text):
        out |= {(house, box, n) for n in span(a, b)}
    return out


def is_bundle(signatura):
    return bool(re.search(r"D\.\d+-\d+", signatura))


def bne_key(text):
    m = re.fullmatch(r"\s*((?:MSS|RES)/\d+(?:/\d+)+).*", text.upper(), re.S)
    return m.group(1) if m else None


def bne_keys(text):
    """Item-level shelfmarks and their parents, so MSS/20212/29/1 also covers MSS/20212/29."""
    out = set()
    for mark in re.findall(r"\b((?:MSS|RES)/\d+(?:/\d+)+)", text.upper()):
        parts = mark.split("/")
        out |= {"/".join(parts[:n]) for n in range(3, len(parts) + 1)}
    return out


def doc_state(audit, doc, method):
    word = {"complete": "read", "partial": "part"}.get(audit or "") or {
        "read": "read", "read in part": "part", "not read": "not-read", "not applicable": "no-target",
    }.get(doc.get("read") or "")
    if word:
        return word
    if method.startswith(SOLVED):
        return "covered"
    return "no-target" if method == "not applicable" else "not-read"


def queue_state(proposed):
    """State behind the status Cyphersolver proposes to send to DECODE for a record."""
    if proposed.startswith("Partially"):
        return "part"
    if proposed.startswith(("N/A", "No cipher")):
        return "no-target"
    return "not-read" if proposed.startswith(("Non-decrypted", "unknown")) else "covered"


def load(repo):
    """Yield (name, text) for the files needed, from one `git archive` of origin/main."""
    paths = ["catalogue.json", "research/leads.json", "docs/message-audit.csv", "decode_updates",
             ":(glob)targets/*/profile.json"]
    blob = subprocess.run(["git", "-C", repo, "archive", "origin/main", *paths], check=True, capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        for member in tar:
            if member.isfile():
                yield member.name, tar.extractfile(member).read().decode("utf-8")


def main(repo):
    files = dict(load(repo))
    commit = subprocess.run(["git", "-C", repo, "log", "-1", "--format=%h, %cs", "origin/main"], check=True,
                            capture_output=True, text=True).stdout.strip()
    audit = {r["message_id"]: r["extent"] for r in csv.DictReader(io.StringIO(files["docs/message-audit.csv"]))}
    held = {}  # key -> {(state, where)}

    def add(text, state, where):
        keys = decode_ids(text) | {("PARES", k) for k in pares_keys(text)} | {("BNE", k) for k in bne_keys(text)}
        keys |= {("PARES-id", i) for i in re.findall(r"PARES (?:description )?(\d{6,8})\b", text)}
        for k in keys:
            held.setdefault(k, set()).add((state, where))

    for name, text in files.items():
        if name.startswith("targets/"):
            target, prof = name.split("/")[1], json.loads(text)
            method = prof.get("outcome", {}).get("method") or ""
            for doc in prof["documents"]:
                state = doc_state(audit.get(f"{target}/{doc.get('id')}"), doc, method)
                add(f"{doc.get('id')} ; {doc.get('shelfmark')}", state, target)
            for k in decode_ranges(prof.get("title", "")):
                held.setdefault(k, set()).add(("covered", target))
        elif name == "decode_updates/queue.json":
            for target, entry in json.loads(text)["targets"].items():
                for rec, info in (entry.get("records") or {}).items():
                    state = queue_state(info.get("proposed") or "")
                    held.setdefault(("DECODE", rec.lstrip("R")), set()).add((state, target))
        elif name.startswith("decode_updates/decryptions/R"):
            add(Path(name).stem, "covered", "decode_updates")
    for name, field in (("catalogue.json", "entries"), ("research/leads.json", "leads")):
        for e in json.loads(files[name])[field]:
            tag = "catalogue" if field == "entries" else "lead"
            text = " ; ".join(json.dumps(e.get(f) or "", ensure_ascii=False) for f in ("title", "shelfmark", "folio_note", "links", "status"))
            add(text, "listed", f"{tag} {e['id']}")

    def rows():
        for ln in open(HERE / "decode-records.jsonl", encoding="utf-8"):
            i = json.loads(ln)["id"]
            yield "DECODE", i, held.get(("DECODE", i), set()), False
        for ln in open(HERE / "pares-hits.jsonl", encoding="utf-8"):
            r = json.loads(ln)
            hits = set(held.get(("PARES-id", r["id"]), set()))
            for k in pares_keys(r["signatura"]):
                hits |= held.get(("PARES", k), set())
            yield "PARES", r["id"], hits, is_bundle(r["signatura"])
        for ln in open(HERE / "bne-records.jsonl", encoding="utf-8"):
            r = json.loads(ln)
            yield "BNE", r["id"], held.get(("BNE", bne_key(r.get("callno") or "")), set()), False

    print(f"# Cyphersolver origin/main {commit}; written by upstream_status.py")
    print("source\trecord\tstate\twhere")
    for source, record, hits, bundle in rows():
        if not hits:
            continue
        best = min((s for s, _ in hits), key=ORDER.index)
        where = sorted({w for _, w in hits if w != "decode_updates"}) or ["decode_updates"]
        state = "listed" if bundle else best
        print(f"{source}\t{record}\t{state}\t{'; '.join(where[:6])}")


def read_status(path, source):
    """{record: (state, where)} for one source, for the rank_*.py scripts."""
    try:
        lines = [ln for ln in open(path, encoding="utf-8") if not ln.startswith("#")]
    except FileNotFoundError:
        return {}
    return {r["record"]: (r["state"], r["where"]) for r in csv.DictReader(lines, delimiter="\t") if r["source"] == source}


if __name__ == "__main__":
    main(sys.argv[1])
