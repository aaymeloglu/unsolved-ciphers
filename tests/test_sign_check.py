"""tools/sign_check.py: the crop page shows no reading, and only a full match settles a place."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("sign_check", ROOT / "tools" / "sign_check.py")
sc = importlib.util.module_from_spec(spec)
sys.modules["sign_check"] = sc
spec.loader.exec_module(sc)


@pytest.mark.parametrize("person,taken,edit,want", [
    ("553", "553", False, "same"),
    ("5?3", "553", False, "partial"),
    ("453", "459", False, "differs"),
    ("4?3", "459", False, "differs"),
    ("55", "553", False, "differs"),
    ("", "553", False, "skipped"),
    ("553", "553", True, "edit"),
])
def test_verdict(person, taken, edit, want):
    assert sc.verdict(person, taken, edit) == want


def test_parse_and_record():
    answers = sc.parse_answers("r664 L14 t1 = 553\nr664 L22 t10 = 453  # 3 over a 9\nr660 L1 t1 = -\n")
    assert answers["r664 L22 t10"] == ("453", "3 over a 9") and answers["r660 L1 t1"] == ("", "")
    places = [{"id": "r664 L14 t1", "frozen": "553", "taken": "553"},
              {"id": "r664 L22 t10", "frozen": "45{9/3}", "taken": "459"},
              {"id": "r660 L1 t1", "frozen": "165", "taken": "165"},
              {"id": "r664 L42 t5", "frozen": "451", "taken": "551", "edit": "1"}]
    assert [r[4] for r in sc.record(answers, places)] == ["same", "differs", "skipped", "edit"]
    with pytest.raises(ValueError):
        sc.record({"nowhere": ("1", "")}, places)
    with pytest.raises(ValueError):
        sc.parse_answers("a = 1\na = 2")


def test_build_page_has_no_reading(tmp_path):
    Image.new("RGB", (200, 100), "white").save(tmp_path / "p.png")
    boxes = [{"id": "L1 t2", "page": "p.png", "box": [10, 10, 110, 60], "target": [40, 70], "note": "the struck group"}]
    page = sc.build(boxes, tmp_path, tmp_path / "check")
    text = page.read_text()
    assert 'data-id="L1 t2"' in text and "the struck group" in text
    im = Image.open(tmp_path / "check" / "01.png")
    assert im.size == (300, 150 + 36)
    assert im.getpixel((150, 150 + 18)) == (214, 0, 110) and im.getpixel((10, 150 + 18)) == (245, 245, 245)
    assert im.getpixel((150, 75)) == (255, 255, 255)        # nothing drawn on the crop itself
    with pytest.raises(ValueError):
        sc.build([dict(boxes[0], target=[5, 20])], tmp_path, tmp_path / "x")


def test_cli_record(tmp_path):
    (tmp_path / "a.txt").write_text("x = 12?\ny = 31\n")
    (tmp_path / "p.tsv").write_text("id\tfrozen\ttaken\nx\t12{3/5}\t123\ny\t31\t31\n")
    sc.main(["record", str(tmp_path / "a.txt"), str(tmp_path / "p.tsv"), "-o", str(tmp_path / "h.tsv"), "--by", "A Person", "--date", "2026-12-09"])
    rows = [l.split("\t") for l in (tmp_path / "h.tsv").read_text().splitlines() if not l.startswith("#")]
    assert rows[1][:5] == ["x", "12{3/5}", "123", "12?", "partial"] and rows[2][4] == "same"
