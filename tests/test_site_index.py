"""Every cipher folder has a row on the Pages index, whatever the outcome."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = re.compile(r"^[a-z-]+-\d{4}(-\d{2}|-\d{4})?$")

# Folders shown on the index under another folder's row: folder -> text that row must contain.
COVERED_BY = {
    "ferdinand-1634": "ferdinand-reading.html",
}


def target_folders():
    for readme in sorted(ROOT.glob("*/README.md")) + sorted(ROOT.glob("*/*/README.md")):
        rel = readme.parent.relative_to(ROOT)
        if TARGET.match(rel.name) and all(not part.startswith((".", "_")) for part in rel.parts):
            yield rel.as_posix()


def test_every_target_folder_is_on_the_index():
    index = (ROOT / "docs" / "index.html").read_text()
    folders = list(target_folders())
    assert "amiens-1513" in folders and "milan-1494/niccolini-1492" in folders
    missing = [f for f in folders
               if COVERED_BY.get(f, f"/main/{f}") not in index]
    assert not missing, (
        f"no row on the Pages index for {missing}: add one in index() in docs/_build_site.py "
        "(open and failed attempts included) and regenerate"
    )


def test_every_page_has_a_language_a_main_landmark_and_a_skip_link():
    pages = sorted((ROOT / "docs").glob("*.html"))
    assert len(pages) >= 16
    for path in pages:
        page = path.read_text()
        assert page.startswith('<!DOCTYPE html>\n<html lang="en">'), path.name
        assert page.count("<main ") == 1 and '<main id="main"' in page, path.name
        body = page.split("<body>", 1)[1].lstrip()
        assert body.startswith('<a class="skip" href="#main">Skip to content</a>'), path.name


def test_wide_tables_scroll_in_a_named_box_the_keyboard_can_reach():
    for path in sorted((ROOT / "docs").glob("*-reading.html")):
        page = path.read_text()
        boxes = re.findall(r'<div class=[\'"]scroll[^>]*>', page)
        assert page.count("<table") == len(boxes), f"{path.name}: wrap each table with scroll() or region() from docs/_parts.py"
        labels = [re.search(r'role="region" aria-label="([^"]+)" tabindex="0"', box) for box in boxes]
        assert all(labels), path.name
        names = [m.group(1) for m in labels]
        assert len(set(names)) == len(names), (path.name, names)
        assert not re.search(r"<th[^>]*>\s*</th>", page), path.name
