#!/usr/bin/env python3
"""Pre-flight check before proposing or starting a historical cipher target.

Checks live upstream and local sources so an agent cannot waste a run on a
cipher that is already solved, claimed, reserved, or in an open pull request:

  1. Fetches origin/main in a local dbourdeau/cyphersolver checkout (unless
     --no-fetch) and checks catalogue.json, research/leads.json, targets/
     (folder names, profile.json, NOTES.md), results.json and docs/people/.
  2. Queries live GitHub open PRs, merged PRs, and open issues (claims and
     lead reservations) on dbourdeau/cyphersolver via `gh`.
  3. Checks this repository's TARGETS.md and live open PRs on GitHub.

Fails closed: if `git fetch` or `gh` fails, exits 2 and never prints CLEAR.

Examples:
    python3 tools/check_open.py 8924 Ewsum "inv. 201"
    python3 tools/check_open.py --id 8924 --id 8925 --term Ewsum
    python3 tools/check_open.py --json 2836 Kronauer

Exit codes:
    0  CLEAR    all checks ran and found no blocking hit
    1  BLOCKED  at least one blocking hit found
    2  ERROR    pre-flight could not complete (offline, unauthenticated, bad args)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable, Sequence

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CYPHERSOLVER = Path(
    os.environ.get("CYPHERSOLVER_REPO", str(REPO_ROOT.parent / "cyphersolver"))
)
UPSTREAM_GH = "dbourdeau/cyphersolver"
LOCAL_GH = "aaymeloglu/unsolved-ciphers"

RANGE_RE = re.compile(
    r"(?<![0-9a-fA-F])(\d{1,6})\s*[-–—]\s*(\d{1,6})(?![0-9a-fA-F])"
)
CAT_PREFIX_RE = re.compile(
    r"(?:catalogue|cat\.?|entry|entries|lead|leads|ids?|nos?\.?|#)\s*$",
    re.IGNORECASE,
)
PIGPEN_HINT_RE = re.compile(
    r"\b(?:pigpen|box[- ](?:and[- ]dot|alphabet)|square signs?|grid script|dot(?:ted|s)?\s+(?:box|cell|grid|square))\b",
    re.IGNORECASE,
)

RunFn = Callable[[Sequence[str]], tuple[int, str, str]]


@dataclass
class Hit:
    source: str
    severity: str  # "blocked" or "note"
    summary: str
    detail: str = ""


@dataclass
class Report:
    verdict: str  # "CLEAR", "BLOCKED", "ERROR"
    cyphersolver_commit: str = ""
    ids: list[int] = field(default_factory=list)
    terms: list[str] = field(default_factory=list)
    catalogue_entries: list[dict] = field(default_factory=list)
    hits: list[Hit] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


def default_run(cmd: Sequence[str]) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
        return proc.returncode, proc.stdout, proc.stderr
    except OSError as exc:
        return 127, "", str(exc)


def _looks_like_year(n: int) -> bool:
    return 1400 <= n <= 2030


def id_in_text(cat_id: int, text: str) -> bool:
    """True if cat_id appears as a standalone ID or inside a short numeric range.

    Avoids matching hex hashes, ISO dates, or bare year ranges like 1593-1594.
    """
    if not text:
        return False

    exact_pat = re.compile(rf"(?<![0-9a-fA-F.]){cat_id}(?![0-9a-fA-F.])")
    for m in exact_pat.finditer(text):
        start, end = m.start(), m.end()
        after = text[end : end + 6]
        if re.match(r"-\d{2}-\d{2}\b", after):
            continue  # ISO date YYYY-MM-DD
        if _looks_like_year(cat_id):
            before = text[max(0, start - 20) : start]
            if not CAT_PREFIX_RE.search(before):
                continue
        return True

    for m in RANGE_RE.finditer(text):
        lo, hi = int(m.group(1)), int(m.group(2))
        if not (lo <= cat_id <= hi and 0 < hi - lo <= 500):
            continue
        if _looks_like_year(lo) and _looks_like_year(hi):
            before = text[max(0, m.start() - 20) : m.start()]
            if not CAT_PREFIX_RE.search(before):
                continue
        return True

    return False


def term_in_text(term: str, text: str) -> bool:
    """Case-insensitive match for a non-numeric search term."""
    t = term.strip()
    if not t or not text:
        return False
    if len(t) <= 3 and t.isalnum():
        return bool(re.search(rf"\b{re.escape(t)}\b", text, re.IGNORECASE))
    return t.lower() in text.lower()


def check_catalogue_record(entry: dict, table_name: str) -> list[Hit]:
    """Inspect a catalogue.json or research/leads.json entry for blockers/notes."""
    hits: list[Hit] = []
    cid = entry.get("id")
    label = f"{table_name} #{cid}"

    if entry.get("writeup"):
        hits.append(Hit(label, "blocked", f"has writeup: {entry['writeup']}"))
    if entry.get("outcome"):
        hits.append(Hit(label, "blocked", f"has outcome: {entry['outcome']}"))
    if entry.get("open") is False:
        hits.append(Hit(label, "blocked", "marked open=false"))

    reserved = entry.get("reserved")
    if reserved:
        hits.append(Hit(label, "blocked", f"reserved: {reserved}"))

    vetting = entry.get("vetting")
    if isinstance(vetting, dict):
        verdict = vetting.get("verdict")
        if verdict and verdict != "open":
            hits.append(Hit(label, "blocked", f"vetting verdict is '{verdict}'"))
        key_check = vetting.get("key_check") or vetting.get("key_held") or ""
        if key_check:
            hits.append(Hit(label, "note", f"key_check: {key_check[:180]}"))

    blob_parts = [
        str(entry.get(k, "")) for k in ("title", "status", "folio_note", "score_note")
    ]
    if isinstance(vetting, dict):
        blob_parts.append(str(vetting.get("key_check", "")))
        blob_parts.append(str(vetting.get("key_held", "")))
        seen = vetting.get("seen")
        if isinstance(seen, dict):
            blob_parts.append(str(seen.get("extent", "")))
            blob_parts.append(str(seen.get("cipher", "")))
    blob = " ".join(blob_parts)
    if PIGPEN_HINT_RE.search(blob):
        hits.append(
            Hit(
                label,
                "note",
                "box/dot/pigpen signs mentioned: single-letter dot slips often cap strict verbatim share under 95%",
            )
        )
    return hits


def check_github_items(
    items: Sequence[dict],
    source_prefix: str,
    ids: Sequence[int],
    terms: Sequence[str],
    shelfmarks: Sequence[str] = (),
) -> list[Hit]:
    """Match PRs or issues against IDs, explicit terms, and exact shelfmarks."""
    hits: list[Hit] = []
    seen_numbers: set[int] = set()
    for item in items:
        num = item.get("number")
        if num in seen_numbers:
            continue
        title = item.get("title") or ""
        body = item.get("body") or ""
        branch = item.get("headRefName") or ""
        state = (item.get("state") or "").upper()
        url = item.get("url") or ""
        haystack = "\n".join((title, branch, body))

        reasons: list[str] = []
        for cid in ids:
            if id_in_text(cid, haystack):
                reasons.append(f"id {cid}")
        for t in terms:
            if term_in_text(t, haystack):
                reasons.append(f"term '{t}'")
        for sm in shelfmarks:
            if sm and term_in_text(sm, haystack):
                reasons.append("shelfmark")

        if reasons:
            seen_numbers.add(num)
            state_tag = f" [{state}]" if state else ""
            hits.append(
                Hit(
                    source=f"{source_prefix} #{num}{state_tag}",
                    severity="blocked",
                    summary=f"{title} ({', '.join(reasons)})",
                    detail=url,
                )
            )
    return hits


def check_targets_md(
    text: str, ids: Sequence[int], terms: Sequence[str], shelfmarks: Sequence[str] = ()
) -> list[Hit]:
    """Check unsolved-ciphers TARGETS.md lines for existing coverage."""
    hits: list[Hit] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        reasons: list[str] = []
        for cid in ids:
            if id_in_text(cid, line):
                reasons.append(f"id {cid}")
        for t in terms:
            if term_in_text(t, line):
                reasons.append(f"term '{t}'")
        for sm in shelfmarks:
            if sm and term_in_text(sm, line):
                reasons.append("shelfmark")
        if reasons:
            hits.append(
                Hit(
                    source=f"TARGETS.md:{lineno}",
                    severity="blocked",
                    summary=f"{line.strip()[:120]} ({', '.join(reasons)})",
                )
            )
    return hits


def _git_show_json(repo: Path, ref_path: str, run: RunFn) -> tuple[dict | list | None, str | None]:
    rc, out, err = run(["git", "-C", str(repo), "show", ref_path])
    if rc != 0:
        return None, f"git show {ref_path} failed: {err.strip()}"
    try:
        return json.loads(out), None
    except json.JSONDecodeError as exc:
        return None, f"invalid JSON in {ref_path}: {exc}"


def _parse_git_grep_paths(stdout: str, ref: str) -> list[str]:
    prefix = f"{ref}:"
    paths: list[str] = []
    for line in stdout.splitlines():
        p = line[len(prefix) :] if line.startswith(prefix) else line
        if p and p not in paths:
            paths.append(p)
    return paths


def _check_cyphersolver_repo(
    repo: Path,
    ref: str,
    ids: Sequence[int],
    terms: Sequence[str],
    fetch: bool,
    run: RunFn,
    report: Report,
) -> list[str]:
    """Run all checks against the cyphersolver git checkout. Returns shelfmarks found."""
    if not (repo / ".git").exists():
        report.errors.append(
            f"cyphersolver repo not found at {repo} (pass --cyphersolver PATH or set CYPHERSOLVER_REPO)"
        )
        return []

    if fetch:
        rc, _, err = run(["git", "-C", str(repo), "fetch", "origin", "main"])
        if rc != 0:
            report.errors.append(f"git fetch origin main failed in {repo}: {err.strip()}")
            return []

    rc, out, err = run(
        ["git", "-C", str(repo), "log", "-1", "--format=%h %cs", ref]
    )
    if rc != 0:
        report.errors.append(f"could not resolve {ref} in {repo}: {err.strip()}")
        return []
    report.cyphersolver_commit = out.strip()

    shelfmarks: list[str] = []

    # 1. catalogue.json and research/leads.json
    if ids:
        id_set = set(ids)
        cat_data, err_msg = _git_show_json(repo, f"{ref}:catalogue.json", run)
        if err_msg:
            report.errors.append(err_msg)
        else:
            entries = cat_data.get("entries", []) if isinstance(cat_data, dict) else cat_data
            for e in entries:
                if e.get("id") in id_set:
                    report.catalogue_entries.append(
                        {
                            "id": e.get("id"),
                            "year": e.get("year"),
                            "title": e.get("title", ""),
                            "correspondents": e.get("correspondents", ""),
                            "shelfmark": e.get("shelfmark", ""),
                            "cls": e.get("cls", ""),
                            "language": e.get("language", ""),
                            "verdict": (e.get("vetting") or {}).get("verdict", ""),
                        }
                    )
                    if e.get("shelfmark"):
                        shelfmarks.append(e["shelfmark"])
                    report.hits.extend(check_catalogue_record(e, "catalogue.json"))

        leads_data, err_msg = _git_show_json(repo, f"{ref}:research/leads.json", run)
        if err_msg:
            report.errors.append(err_msg)
        else:
            leads = leads_data.get("leads", []) if isinstance(leads_data, dict) else leads_data
            for e in leads:
                if e.get("id") in id_set:
                    report.hits.extend(check_catalogue_record(e, "research/leads.json"))

    # 2. target directory names under origin/main:targets/
    rc, out, err = run(["git", "-C", str(repo), "ls-tree", "--name-only", ref, "targets/"])
    if rc != 0:
        report.errors.append(f"git ls-tree targets/ failed: {err.strip()}")
    else:
        dir_names = [line.split("/", 1)[-1] for line in out.splitlines() if line.strip()]
        for d in dir_names:
            for cid in ids:
                if id_in_text(cid, d):
                    report.hits.append(
                        Hit(f"{ref}:targets/{d}", "blocked", f"target folder name matches id {cid}")
                    )
            for t in terms:
                if term_in_text(t, d):
                    report.hits.append(
                        Hit(f"{ref}:targets/{d}", "blocked", f"target folder name matches term '{t}'")
                    )

    # 3. Scoped git grep across targets/*/profile.json, targets/*/NOTES.md, results.json, docs/people/*.html
    scope = [
        "targets/*/profile.json",
        "targets/*/NOTES.md",
        "results.json",
        "docs/people/",
    ]
    matched_paths: dict[str, set[str]] = {}

    for cid in ids:
        pat = rf"(^|[^0-9a-fA-F.]){cid}([^0-9a-fA-F.]|$)"
        rc, out, err = run(["git", "-C", str(repo), "grep", "-E", pat, ref, "--", *scope])
        if rc not in (0, 1):
            report.errors.append(f"git grep failed for id {cid}: {err.strip()}")
            continue
        if rc == 0:
            prefix = f"{ref}:"
            for line in out.splitlines():
                rest = line[len(prefix) :] if line.startswith(prefix) else line
                path, _, text = rest.partition(":")
                if id_in_text(cid, text):
                    matched_paths.setdefault(path, set()).add(f"id {cid}")

    # Range check for IDs (e.g. 8925 inside "8924–8930")
    if ids:
        rc, out, err = run(
            [
                "git",
                "-C",
                str(repo),
                "grep",
                "-E",
                r"[0-9]{2,6}[-–—][0-9]{2,6}",
                ref,
                "--",
                "targets/*/profile.json",
                "targets/*/NOTES.md",
                "results.json",
            ]
        )
        if rc not in (0, 1):
            report.errors.append(f"git grep range check failed: {err.strip()}")
        elif rc == 0:
            prefix = f"{ref}:"
            for line in out.splitlines():
                rest = line[len(prefix) :] if line.startswith(prefix) else line
                path, _, text = rest.partition(":")
                for cid in ids:
                    if id_in_text(cid, text):
                        matched_paths.setdefault(path, set()).add(f"id {cid} (range)")

    for t in list(terms) + shelfmarks:
        rc, out, err = run(["git", "-C", str(repo), "grep", "-l", "-i", "-F", t, ref, "--", *scope])
        if rc not in (0, 1):
            report.errors.append(f"git grep failed for term '{t}': {err.strip()}")
            continue
        if rc == 0:
            label = f"term '{t}'" if t in terms else "shelfmark"
            for path in _parse_git_grep_paths(out, ref):
                matched_paths.setdefault(path, set()).add(label)

    for path, reasons in sorted(matched_paths.items()):
        report.hits.append(
            Hit(
                source=f"{ref}:{path}",
                severity="blocked",
                summary=f"already present in cyphersolver ({', '.join(sorted(reasons))})",
            )
        )

    return shelfmarks


def _gh_json(args: Sequence[str], run: RunFn, report: Report, label: str) -> list[dict] | None:
    rc, out, err = run(["gh", *args])
    if rc != 0:
        report.errors.append(f"gh {label} failed: {err.strip() or f'exit {rc}'}")
        return None
    try:
        data = json.loads(out)
        if not isinstance(data, list):
            report.errors.append(f"gh {label} returned non-list JSON")
            return None
        return data
    except json.JSONDecodeError as exc:
        report.errors.append(f"gh {label} invalid JSON: {exc}")
        return None


def _check_github(
    ids: Sequence[int],
    terms: Sequence[str],
    shelfmarks: Sequence[str],
    run: RunFn,
    report: Report,
) -> None:
    """Query live GitHub PRs and issues on dbourdeau/cyphersolver and local repo."""
    # 1. Exhaustive scan of all open PRs on dbourdeau/cyphersolver (catches ranges & branch names)
    open_prs = _gh_json(
        [
            "pr",
            "list",
            "--repo",
            UPSTREAM_GH,
            "--state",
            "open",
            "--limit",
            "500",
            "--json",
            "number,title,state,url,headRefName,body",
        ],
        run,
        report,
        f"open PRs ({UPSTREAM_GH})",
    )
    if open_prs is not None:
        if len(open_prs) >= 500:
            report.hits.append(
                Hit(UPSTREAM_GH, "note", "open PR list hit 500 cap; targeted search also run")
            )
        report.hits.extend(
            check_github_items(open_prs, f"{UPSTREAM_GH} PR", ids, terms, shelfmarks)
        )

    # 2. Exhaustive scan of all open issues on dbourdeau/cyphersolver (14-day claims & reservations)
    open_issues = _gh_json(
        [
            "issue",
            "list",
            "--repo",
            UPSTREAM_GH,
            "--state",
            "open",
            "--limit",
            "500",
            "--json",
            "number,title,state,url,body",
        ],
        run,
        report,
        f"open issues ({UPSTREAM_GH})",
    )
    if open_issues is not None:
        report.hits.extend(
            check_github_items(open_issues, f"{UPSTREAM_GH} issue", ids, terms, shelfmarks)
        )

    # 3. Targeted search over ALL PRs (catches merged/recently-closed PRs)
    queries = [str(cid) for cid in ids] + [t for t in terms if len(t.strip()) >= 3]
    seen_pr_nums = {
        int(m.group(1))
        for h in report.hits
        if h.source.startswith(f"{UPSTREAM_GH} PR #")
        and (m := re.search(r"#(\d+)", h.source))
    }
    for q in queries:
        prs = _gh_json(
            [
                "pr",
                "list",
                "--repo",
                UPSTREAM_GH,
                "--state",
                "all",
                "--limit",
                "20",
                "--search",
                q,
                "--json",
                "number,title,state,url,headRefName,body",
            ],
            run,
            report,
            f"PR search '{q}' ({UPSTREAM_GH})",
        )
        if prs is None:
            continue
        filtered = [p for p in prs if p.get("number") not in seen_pr_nums]
        hits = check_github_items(filtered, f"{UPSTREAM_GH} PR", ids, terms, shelfmarks)
        for h in hits:
            if m := re.search(r"#(\d+)", h.source):
                seen_pr_nums.add(int(m.group(1)))
            report.hits.append(h)

    # 4. Open PRs on aaymeloglu/unsolved-ciphers
    local_prs = _gh_json(
        [
            "pr",
            "list",
            "--repo",
            LOCAL_GH,
            "--state",
            "open",
            "--limit",
            "100",
            "--json",
            "number,title,state,url,headRefName,body",
        ],
        run,
        report,
        f"open PRs ({LOCAL_GH})",
    )
    if local_prs is not None:
        report.hits.extend(
            check_github_items(local_prs, f"{LOCAL_GH} PR", ids, terms, shelfmarks)
        )


def run_check(
    ids: Sequence[int],
    terms: Sequence[str],
    cyphersolver_repo: Path = DEFAULT_CYPHERSOLVER,
    local_repo: Path = REPO_ROOT,
    fetch: bool = True,
    ref: str = "origin/main",
    run: RunFn = default_run,
) -> Report:
    report = Report(verdict="CLEAR", ids=list(ids), terms=list(terms))

    shelfmarks = _check_cyphersolver_repo(
        cyphersolver_repo, ref, ids, terms, fetch, run, report
    )
    _check_github(ids, terms, shelfmarks, run, report)

    targets_md = local_repo / "TARGETS.md"
    if targets_md.exists():
        report.hits.extend(
            check_targets_md(targets_md.read_text(errors="replace"), ids, terms, shelfmarks)
        )
    else:
        report.errors.append(f"TARGETS.md not found at {targets_md}")

    if report.errors:
        report.verdict = "ERROR"
    elif any(h.severity == "blocked" for h in report.hits):
        report.verdict = "BLOCKED"
    else:
        report.verdict = "CLEAR"
    return report


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Fail-closed pre-flight check that a Cyphersolver candidate is genuinely open."
    )
    ap.add_argument(
        "inputs",
        nargs="*",
        help="Catalogue IDs (integers) and/or search terms (names, shelfmarks).",
    )
    ap.add_argument("--id", dest="ids", action="append", type=int, default=[], help="Catalogue ID.")
    ap.add_argument("--term", dest="terms", action="append", default=[], help="Search term.")
    ap.add_argument(
        "--cyphersolver",
        type=Path,
        default=DEFAULT_CYPHERSOLVER,
        help=f"Path to local dbourdeau/cyphersolver checkout (default: {DEFAULT_CYPHERSOLVER}).",
    )
    ap.add_argument(
        "--no-fetch",
        action="store_true",
        help="Skip `git fetch origin main` (for offline tests only; do not use for real picks).",
    )
    ap.add_argument("--json", action="store_true", help="Emit JSON report.")
    ns = ap.parse_args(argv)
    for item in ns.inputs:
        if item.isdigit():
            ns.ids.append(int(item))
        else:
            ns.terms.append(item)
    ns.ids = sorted(set(ns.ids))
    ns.terms = list(dict.fromkeys(t.strip() for t in ns.terms if t.strip()))
    return ns


def format_report(report: Report) -> str:
    lines: list[str] = []
    commit = f" (cyphersolver origin/main @ {report.cyphersolver_commit})" if report.cyphersolver_commit else ""
    lines.append(f"VERDICT: {report.verdict}{commit}")
    if report.ids or report.terms:
        parts = []
        if report.ids:
            parts.append("ids=" + ",".join(map(str, report.ids)))
        if report.terms:
            parts.append("terms=" + ", ".join(repr(t) for t in report.terms))
        lines.append("Checked: " + " | ".join(parts))

    if report.catalogue_entries:
        lines.append("\nCatalogue metadata:")
        for e in report.catalogue_entries:
            lines.append(
                f"  #{e['id']} ({e['year']}, cls {e['cls']}, {e['language']}, verdict={e['verdict'] or 'none'}): "
                f"{e['title']} | {e['correspondents']} | {e['shelfmark']}"
            )

    blocked = [h for h in report.hits if h.severity == "blocked"]
    notes = [h for h in report.hits if h.severity != "blocked"]

    if blocked:
        lines.append(f"\nBLOCKING HITS ({len(blocked)}):")
        for h in blocked:
            extra = f" -> {h.detail}" if h.detail else ""
            lines.append(f"  - [{h.source}] {h.summary}{extra}")

    if notes:
        lines.append(f"\nNOTES ({len(notes)}):")
        for h in notes:
            lines.append(f"  - [{h.source}] {h.summary}")

    if report.errors:
        lines.append(f"\nERRORS ({len(report.errors)}):")
        for err in report.errors:
            lines.append(f"  - {err}")

    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    ns = parse_args(sys.argv[1:] if argv is None else argv)
    if not ns.ids and not ns.terms:
        print("ERROR: provide at least one catalogue ID or search term.", file=sys.stderr)
        return 2

    report = run_check(
        ids=ns.ids,
        terms=ns.terms,
        cyphersolver_repo=ns.cyphersolver,
        fetch=not ns.no_fetch,
    )
    if ns.json:
        print(json.dumps(asdict(report), indent=2))
    else:
        print(format_report(report))
    return {"CLEAR": 0, "BLOCKED": 1, "ERROR": 2}[report.verdict]


if __name__ == "__main__":
    raise SystemExit(main())
