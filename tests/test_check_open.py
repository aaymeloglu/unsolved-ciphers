"""tools/check_open.py: fail-closed pre-flight check against live Cyphersolver and local state."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_open", ROOT / "tools" / "check_open.py")
co = importlib.util.module_from_spec(spec)
sys.modules["check_open"] = co
spec.loader.exec_module(co)


@pytest.mark.parametrize(
    "cid,text,want",
    [
        (8925, "catalogue 8925", True),
        (8925, "Willem Lodewijk (8924–8930) · key 26", True),
        (8925, "ids 8924-8930", True),
        (8925, "margin 0.8925 in check_194.py", False),
        (8925, "sha256 a8925f31c0", False),
        (1593, "Dated 1593-06-26 at Leeuwarden", False),
        (1593, "Campaign of 1593-1594 around Coevorden", False),
        (1593, "catalogue 1593 in BnF", True),
        (1593, "entries #1590-1595", True),
        (566, "nassau1620 (No. 566)", True),
    ],
)
def test_id_in_text(cid, text, want):
    assert co.id_in_text(cid, text) is want


def test_term_in_text():
    assert co.term_in_text("Ewsum", "Caspar van ewsum, 1593")
    assert not co.term_in_text("Ewsum", "Caspar van Eysinga")
    assert co.term_in_text("BnF", "MS BnF fr. 123")
    assert not co.term_in_text("BnF", "abcBnFdef")


def test_check_catalogue_record():
    entry = {
        "id": 8925,
        "title": "Nassau to Ewsum",
        "vetting": {
            "verdict": "open",
            "key_check": "Possible related box alphabet in KHA A23-311.",
        },
    }
    hits = co.check_catalogue_record(entry, "catalogue.json")
    assert all(h.severity == "note" for h in hits)
    assert any("pigpen" in h.summary for h in hits)
    assert any("key_check" in h.summary for h in hits)

    blocked_entry = {
        "id": 1317,
        "reserved": {"by": "someone"},
        "writeup": "tranchedini1448",
        "vetting": {"verdict": "read"},
    }
    bhits = co.check_catalogue_record(blocked_entry, "research/leads.json")
    assert len([h for h in bhits if h.severity == "blocked"]) == 3


def test_check_github_items_catches_ranges_branches_and_shelfmarks():
    prs = [
        {
            "number": 2229,
            "title": "Willem Lodewijk to Caspar van Ewsum, 1593–94 (8924–8930)",
            "state": "OPEN",
            "headRefName": "CraigVG:ewsum1593",
            "url": "https://github.com/dbourdeau/cyphersolver/pull/2229",
            "body": "Groninger Archieven, 696 inv. 201",
        },
        {
            "number": 2705,
            "title": "dorffler1682: p326",
            "state": "OPEN",
            "headRefName": "dorffler",
            "url": "https://github.com/dbourdeau/cyphersolver/pull/2705",
            "body": "unrelated",
        },
    ]
    hits = co.check_github_items(
        prs, "dbourdeau/cyphersolver PR", [8925], [], ["696 inv. 201"]
    )
    assert len(hits) == 1
    assert hits[0].severity == "blocked"
    assert "#2229" in hits[0].source
    assert "id 8925" in hits[0].summary and "shelfmark" in hits[0].summary


def test_parse_args():
    ns = co.parse_args(["8925", "Ewsum", "--id", "8924", "--term", "inv. 201"])
    assert ns.ids == [8924, 8925]
    assert ns.terms == ["inv. 201", "Ewsum"]


def _make_mock_runner(
    *,
    fetch_rc: int = 0,
    gh_rc: int = 0,
    open_prs: list | None = None,
    open_issues: list | None = None,
    merged_prs: list | None = None,
    local_prs: list | None = None,
    cat_entries: list | None = None,
    target_dirs: list[str] | None = None,
    grep_hits: str = "",
):
    def run(cmd):
        if cmd[0] == "git":
            if "fetch" in cmd:
                return (fetch_rc, "", "network error" if fetch_rc else "")
            if "log" in cmd:
                return (0, "abc1234 2026-12-18\n", "")
            if "show" in cmd:
                if cmd[-1].endswith("catalogue.json"):
                    return (0, json.dumps({"entries": cat_entries or []}), "")
                if cmd[-1].endswith("leads.json"):
                    return (0, json.dumps({"leads": []}), "")
            if "ls-tree" in cmd:
                out = "\n".join(f"targets/{d}" for d in (target_dirs or []))
                return (0, out, "")
            if "grep" in cmd:
                return (0 if grep_hits else 1, grep_hits, "")
        if cmd[0] == "gh":
            if gh_rc != 0:
                return (gh_rc, "", "gh auth required")
            if "--repo" in cmd:
                repo = cmd[cmd.index("--repo") + 1]
                if repo == co.LOCAL_GH:
                    return (0, json.dumps(local_prs or []), "")
            if cmd[1] == "issue":
                return (0, json.dumps(open_issues or []), "")
            if "--search" in cmd:
                return (0, json.dumps(merged_prs or []), "")
            return (0, json.dumps(open_prs or []), "")
        raise AssertionError(f"unexpected command: {cmd}")

    return run


def test_run_check_clear_blocked_and_fail_closed(tmp_path):
    cs = tmp_path / "cyphersolver"
    (cs / ".git").mkdir(parents=True)
    local = tmp_path / "unsolved"
    local.mkdir()
    (local / "TARGETS.md").write_text("| 1 | Other cipher | open |\n")

    # 1. Truly open -> CLEAR
    rep = co.run_check(
        [9999],
        ["Example"],
        cyphersolver_repo=cs,
        local_repo=local,
        run=_make_mock_runner(
            cat_entries=[{"id": 9999, "title": "Example", "vetting": {"verdict": "open"}}]
        ),
    )
    assert rep.verdict == "CLEAR"
    assert rep.cyphersolver_commit == "abc1234 2026-12-18"

    # 2. Open PR exists even though catalogue.json says verdict=open -> BLOCKED
    rep2 = co.run_check(
        [8925],
        [],
        cyphersolver_repo=cs,
        local_repo=local,
        run=_make_mock_runner(
            cat_entries=[{"id": 8925, "title": "Ewsum", "vetting": {"verdict": "open"}}],
            open_prs=[
                {
                    "number": 2229,
                    "title": "Ewsum (8924–8930)",
                    "state": "OPEN",
                    "headRefName": "ewsum",
                    "url": "https://example/2229",
                    "body": "",
                }
            ],
        ),
    )
    assert rep2.verdict == "BLOCKED"
    assert any("#2229" in h.source for h in rep2.hits)

    # 3. git fetch fails -> ERROR (fail closed, never CLEAR)
    rep3 = co.run_check(
        [9999],
        [],
        cyphersolver_repo=cs,
        local_repo=local,
        run=_make_mock_runner(fetch_rc=128),
    )
    assert rep3.verdict == "ERROR"
    assert any("git fetch" in e for e in rep3.errors)

    # 4. gh fails -> ERROR (fail closed, never CLEAR)
    rep4 = co.run_check(
        [9999],
        [],
        cyphersolver_repo=cs,
        local_repo=local,
        run=_make_mock_runner(gh_rc=1),
    )
    assert rep4.verdict == "ERROR"
    assert any("gh " in e for e in rep4.errors)
