import json
import os

import pytest
from PIL import Image, ImageDraw

from cipherkit.transcribe import (
    Row,
    _tile_spans,
    align,
    compare,
    consensus,
    disputed,
    find_lines,
    flatten,
    gaps,
    ink_profile,
    layout,
    load_pass,
    main as transcribe_main,
    page_bounds,
    review,
    save_pass,
    strips,
    tokens_match,
)


def test_tokens_match_and_alternatives():
    assert tokens_match("d53", "d53") == "agree"
    assert tokens_match("d53", "{d83/d53}") == "agree_alt"
    assert tokens_match("{d53/d55}", "{d83/d53}") == "agree_alt"
    assert tokens_match("d53", "d83") is None
    assert tokens_match("?", "?") == "agree"
    assert tokens_match("?", "d53") is None


def test_align_does_not_cascade_after_an_insertion():
    a = ["a1", "b2", "c3", "d4", "e5"]
    b = ["a1", "b2", "xx", "c3", "d4", "e5"]
    pairs = align(a, b)
    assert (None, 2) in pairs
    assert (2, 3) in pairs and (4, 5) in pairs


def test_compare_counts_and_disagreements():
    a = [Row(1, "h51 c20 c56 g12".split()), Row(2, "d53 f66 {g99/g98} ?".split())]
    b = [Row(1, "h51 c26 c56 g12 a1".split()), Row(2, "d53 f66 g98 d55".split())]
    c = compare(a, b, ("ctx", "blind"))
    assert c["agree"] == 5 and c["agree_via_alternative"] == 1 and c["differ"] == 2
    assert c["only_blind"] == 1 and c["only_ctx"] == 0
    assert c["disagreements"][0] == {"line": 1, "token": 2, "token_blind": 2, "ctx": "c20", "blind": "c26"}
    assert c["unpaired"] == [{"line": 1, "reader": "blind", "token": 5, "text": "a1"}]
    assert c["agreement_rate"] == round(6 / 8, 4)


def test_consensus_marks_disagreements_and_singletons():
    a = [Row(1, "h51 c20 {g99/g98} d55".split())]
    b = [Row(1, "h51 c26 g98".split())]
    out = consensus(a, b)
    assert out[0].tokens == ["h51", "{c20/c26}", "g98", "{d55/?}"]


def test_pass_file_roundtrip_and_text_format(tmp_path):
    rows = [Row(1, ["a1", "b2"]), Row(2, ["{c3/c4}", "?"])]
    p = str(tmp_path / "pass.json")
    save_pass(rows, p, status="test")
    assert load_pass(p) == rows
    assert json.load(open(p))["status"] == "test"
    t = tmp_path / "pass.txt"
    t.write_text("# comment\na1 b2\n\n{c3/c4} ?\n")
    assert load_pass(str(t)) == rows


@pytest.fixture
def page(tmp_path):
    im = Image.new("L", (400, 300), 255)
    d = ImageDraw.Draw(im)
    for k in range(5):
        d.text((20, 30 + k * 50), "d53 f66 g99 f61 d55 h41 a32 g98 d10 c56", fill=0)
    path = str(tmp_path / "page.png")
    im.save(path)
    return path


def test_find_lines_on_synthetic_page(page):
    im = Image.open(page)
    bands = find_lines(ink_profile(im), min_height=4)
    assert len(bands) == 5
    # Bands are widened to the valleys, so neighbours may touch; the pitch is what matters.
    for (t1, _), (t2, _) in zip(bands, bands[1:]):
        assert 40 < t2 - t1 < 60
    for k, (t, b) in enumerate(bands):
        assert t <= 30 + k * 50 <= b


def test_layout_strips_and_review(page, tmp_path):
    lay = layout(page, rotate=0.0, min_height=4, label="p1")
    assert len(lay["lines"]) == 5 and len(lay["source_sha256"]) == 64
    out = str(tmp_path / "strips")
    m = strips(lay, out)
    assert len(m["strips"]) == 5 and len(m["boards"]) == 2
    assert all(os.path.exists(os.path.join(out, e["file"])) for e in m["strips"])
    assert m["strips"][0]["source_box"][1] == lay["lines"][0][0]  # no rotate/scale: source coords recorded
    rows = [Row(k, "d53 f66 {g99/g98} ?".split()) for k in range(1, 6)]
    other = [Row(k, "d53 f60 g98 d10".split()) for k in range(1, 6)]
    cmp = compare(rows, other)
    page_html = review(lay, rows, key={"d53": "a", "f66": "u", "g98": "do"}, cmp=cmp, title="t")
    assert page_html.count("<section") == 5
    assert 'class="chip disputed"' in page_html and "data:image/jpeg;base64," in page_html
    assert "<span>a</span>" in page_html and "<span>?</span>" in page_html  # g99 not in key


# ---------------------------------------------------------------- framed photographs

def _framed_page(lines=5, frame=60):
    """A pale page inside a dark frame, as a photographed manuscript comes: paper 480 x 680 at
    (60, 60) in a 600 x 800 image, five heavy bars of ink 400 px wide."""
    im = Image.new("L", (600, 800), 20)
    page = Image.new("L", (600 - 2 * frame, 800 - 2 * frame), 245)
    d = ImageDraw.Draw(page)
    for i in range(lines):
        d.rectangle([40, 80 + i * 90, 440, 80 + i * 90 + 18], fill=0)
    im.paste(page, (frame, frame))
    return im


def test_page_bounds_finds_paper():
    l, t, r, b = page_bounds(_framed_page())
    assert abs(l - 60) <= 4 and abs(t - 60) <= 4 and abs(r - 540) <= 4 and abs(b - 740) <= 4


def test_page_bounds_without_frame_is_full_image():
    im = Image.new("L", (300, 200), 240)
    ImageDraw.Draw(im).rectangle([20, 50, 200, 60], fill=0)
    assert page_bounds(im) == (0, 0, 300, 200)


def test_page_bounds_ignores_ruler_and_uneven_frame():
    """A bright strip along one edge (a ruler) and a thicker bottom frame: the paper is the
    largest bright run, not the run touching the edge."""
    im = Image.new("L", (600, 800), 20)
    page = Image.new("L", (480, 600), 245)
    im.paste(page, (60, 60))
    ImageDraw.Draw(im).rectangle([0, 780, 599, 799], fill=230)   # ruler along the bottom edge
    l, t, r, b = page_bounds(im)
    assert abs(l - 60) <= 4 and abs(t - 60) <= 4 and abs(r - 540) <= 4 and abs(b - 660) <= 4


def test_layout_auto_crop_counts_lines(tmp_path):
    """Without a crop the frame rows and the heavy ink rows are both darker than find_lines'
    border level, so every line is masked as a scan edge and the detector finds nothing."""
    p = tmp_path / "f.png"
    _framed_page().save(p)
    assert len(layout(str(p), crop=None, rotate=0.0)["lines"]) != 5
    lay = layout(str(p), crop="auto", rotate=0.0)
    assert len(lay["lines"]) == 5
    box = lay["processing"]["crop"]
    assert isinstance(box, list) and len(box) == 4 and abs(box[0] - 60) <= 4 and abs(box[1] - 60) <= 4
    assert lay["processed_size"] == [box[2] - box[0], box[3] - box[1]]


def test_layout_auto_crop_then_strips_round_trip(tmp_path):
    p = tmp_path / "f.png"
    _framed_page().save(p)
    lay = layout(str(p), crop="auto", rotate=0.0)
    m = strips(lay, str(tmp_path / "strips"))
    assert len(m["strips"]) == 5
    assert m["strips"][0]["source_box"][0] == lay["processing"]["crop"][0]


def test_gaps_between_words():
    """Gaps are half-open column ranges [x0, x1): x0 is the first blank column after an inked
    one, x1 the next inked column. Bars at 10..50, 80..120, 200..240 (inclusive)."""
    strip = Image.new("L", (300, 30), 245)
    d = ImageDraw.Draw(strip)
    for x0 in (10, 80, 200):
        d.rectangle([x0, 5, x0 + 40, 25], fill=0)
    assert gaps(strip, min_gap=12) == [(51, 80), (121, 200)]
    assert gaps(strip, min_gap=30) == [(121, 200)]
    assert gaps(Image.new("L", (100, 20), 245)) == []


def test_gaps_min_ink_ignores_specks():
    strip = Image.new("L", (300, 40), 245)
    d = ImageDraw.Draw(strip)
    d.rectangle([10, 5, 50, 35], fill=0)
    d.rectangle([200, 5, 240, 35], fill=0)
    d.point((120, 20), fill=0)          # one dark pixel in a 40-row column: 2.5 %
    assert gaps(strip, min_gap=12, min_ink=0.05) == [(51, 200)]
    assert gaps(strip, min_gap=12, min_ink=0.02) == [(51, 120), (121, 200)]


def test_gaps_cli_prints_json(tmp_path, capsys):
    from cipherkit.transcribe import main
    strip = Image.new("L", (300, 30), 245)
    d = ImageDraw.Draw(strip)
    for x0 in (10, 80, 200):
        d.rectangle([x0, 5, x0 + 40, 25], fill=0)
    p = str(tmp_path / "s.png")
    strip.save(p)
    assert main(["gaps", p, "--min-gap", "12"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["gaps"] == [[51, 80], [121, 200]] and out["ink_span"] == [10, 241] and out["dark"] is None


def test_gaps_dark_threshold_ignores_show_through(tmp_path, capsys):
    """Two words of black ink with a broad mid-grey smudge between them (writing showing through
    from the other side of the leaf). The strip's own histogram midpoint counts the smudge as
    ink; an explicit `dark` below its level does not."""
    from cipherkit.transcribe import main
    strip = Image.new("L", (400, 40), 245)
    d = ImageDraw.Draw(strip)
    d.rectangle([10, 5, 60, 35], fill=0)
    d.rectangle([300, 5, 350, 35], fill=0)
    d.rectangle([120, 10, 240, 30], fill=150)
    assert gaps(strip, min_gap=12, min_ink=0.1) == [(61, 120), (241, 300)]
    assert gaps(strip, min_gap=12, min_ink=0.1, dark=100) == [(61, 300)]
    p = str(tmp_path / "s.png")
    strip.save(p)
    assert main(["gaps", p, "--dark", "100"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["gaps"] == [[61, 300]] and out["dark"] == 100


# ---------------------------------------------------------------- gradient and curl

def _gradient_page(lines=8, top=250, bottom=150, w=600, h=800, curl=0.0, length=400):
    """Paper darkening from `top` at the first row to `bottom` at the last, eight bars of ink.
    With `curl` the bars tilt more and more down the page, up to `curl` degrees."""
    import math
    im = Image.new("L", (w, h), 255)
    px = im.load()
    for y in range(h):
        v = round(top + (bottom - top) * y / (h - 1))
        for x in range(w):
            px[x, y] = v
    d = ImageDraw.Draw(im)
    for i in range(lines):
        y0 = 80 + i * 85
        rise = length * math.tan(math.radians(curl * i / max(1, lines - 1)))
        d.polygon([(60, y0), (60 + length, y0 - rise), (60 + length, y0 - rise + 14), (60, y0 + 14)], fill=0)
    return im


def test_flatten_recovers_lines_on_gradient_page(tmp_path):
    """The global ink threshold lands inside the paper's range, so the darker foot of the page
    reads as solid ink and the line finder masks it as a scan edge."""
    p = tmp_path / "g.png"
    _gradient_page().save(p)
    assert len(layout(str(p), rotate=0.0)["lines"]) != 8
    lay = layout(str(p), rotate=0.0, flatten=True)
    assert len(lay["lines"]) == 8 and lay["processing"]["flatten"] == 20


def test_flatten_leaves_flat_page_alone(page, tmp_path):
    plain = layout(page, rotate=0.0, min_height=4)
    flat = layout(page, rotate=0.0, min_height=4, flatten=True)
    assert len(flat["lines"]) == len(plain["lines"]) == 5
    assert flat["processing"]["flatten"] == 7 and plain["processing"]["flatten"] is None
    m = strips(flat, str(tmp_path / "s"))
    assert len(m["strips"]) == 5


def test_flatten_output_is_ink_on_white():
    fl = flatten(_gradient_page())
    px = fl.load()
    assert px[300, 40] >= 250 and px[300, 760] >= 250    # paper at both ends of the gradient
    assert px[300, 87] < 60                               # ink stays ink


def test_slabs_find_lines_on_curled_page(tmp_path):
    """Lines level at the top and four degrees off at the foot: one angle cannot serve both,
    so the whole-page profile smears the lower lines together. Bars are kept under 0.85 of
    the width, or their rows read as scan edges."""
    p = tmp_path / "c.png"
    _gradient_page(curl=4.0, top=245, bottom=245, w=2400, length=2000).save(p)
    one = layout(str(p), slabs=1)
    assert len(one["lines"]) != 8 and one["line_rotate"] is None
    lay = layout(str(p), slabs=4)
    assert len(lay["lines"]) == 8 and lay["processing"]["slabs"] == 4
    rots = lay["line_rotate"]
    assert len(rots) == 8 and rots[0] > rots[-1]          # bars rise to the right: residuals fall down the page
    m = strips(lay, str(tmp_path / "s"))
    assert len(m["strips"]) == 8 and "line_rotate" in m["strips"][-1]
    from cipherkit.transcribe import _cut_line, prepare
    im = prepare(Image.open(str(p)), None, lay["processing"]["rotate"], 1.0)
    top, bottom = lay["lines"][-1]
    straight = ink_profile(_cut_line(im, top, bottom, rots[-1]))
    flat = ink_profile(_cut_line(im, top, bottom, 0.0))
    assert max(straight) > max(flat)                      # the residual rotation levels the bar
    assert sum(straight) >= 0.9 * sum(flat)               # and the whole bar stays in the strip


def test_slabs_skip_blank_slabs(tmp_path):
    """Text in the top quarter only: the blank slabs must not turn their grain into lines."""
    im = Image.new("L", (600, 800), 245)
    d = ImageDraw.Draw(im)
    for i in range(3):
        d.rectangle([60, 40 + i * 50, 460, 54 + i * 50], fill=0)
    for y in range(300, 800, 3):                          # faint speckle below the text
        for x in range(60, 460, 7):
            d.point((x, y), fill=200)
    p = tmp_path / "b.png"
    im.save(p)
    lay = layout(str(p), slabs=4)
    assert len(lay["lines"]) == 3


def test_tile_spans_overlap_and_bounds():
    assert _tile_spans(1200, 1) == [(0, 1200)]
    spans = _tile_spans(1200, 3, overlap=0.2)
    assert spans == [(0, 440), (360, 840), (760, 1200)]
    # Adjacent tiles overlap by exactly 20% of the base step (80 px)
    assert spans[0][1] - spans[1][0] == 80
    assert spans[1][1] - spans[2][0] == 80


def test_load_pass_labelled_rows_and_unlabelled_safety(tmp_path):
    # Delimited labels (Dörffler R14 | ..., Deutschlandsberg R1: ..., L05: ...) preserve line numbers
    f1 = tmp_path / "delim.txt"
    f1.write_text("# header\nR14 | 54 154\nR18: 312 23\n")
    assert load_pass(str(f1)) == [Row(14, ["54", "154"]), Row(18, ["312", "23"])]

    # Space-separated L/R labels with strictly increasing numbers preserve skipped clear lines
    f2 = tmp_path / "spaced.txt"
    f2.write_text("L02 LB0 TRB1\nL05 TL1 LB0\n")
    assert load_pass(str(f2), space_labels=True) == [Row(2, ["LB0", "TRB1"]), Row(5, ["TL1", "LB0"])]

    # An entire file of pipe labels must not leave the pipes in the token lists.
    f1.write_text("R14 | north\nR18 | south\n")
    for opt_in in (False, True):
        assert load_pass(str(f1), space_labels=opt_in) == [Row(14, ["north"]), Row(18, ["south"])]


@pytest.mark.parametrize("text", ["R12 R15", "R12 R15\nR14 R18", "R12 R15\nR04 R09", "54 | 12 15"])
def test_load_pass_preserves_ambiguous_tokens(tmp_path, text):
    f = tmp_path / "tokens.txt"
    f.write_text(text)
    assert load_pass(str(f)) == [Row(i, line.split()) for i, line in enumerate(text.splitlines(), 1)]


@pytest.mark.parametrize("text", ["L01: north\nsouth", "L01: north\nL01: south", "L00: north"])
def test_load_pass_rejects_ambiguous_numbering(tmp_path, text):
    f = tmp_path / "rows.txt"
    f.write_text(text)
    with pytest.raises(ValueError, match="mixed labelled|invalid or repeated"):
        load_pass(str(f))


def test_cli_space_labels(tmp_path):
    a, b, out = (str(tmp_path / name) for name in ("a.txt", "b.txt", "cmp.json"))
    (tmp_path / "a.txt").write_text("L02 north\nL05 south\n")
    (tmp_path / "b.txt").write_text("L02 | north\nL05 | west\n")
    assert transcribe_main(["compare", a, b, "--space-labels", "-o", out]) == 0
    cmp = json.loads((tmp_path / "cmp.json").read_text())
    assert cmp["unpaired"] == []
    assert [d["line"] for d in cmp["disagreements"]] == [5]


def test_trim_preserves_isolated_marks_on_a_long_page(tmp_path):
    im = Image.new("L", (600, 1200), 255)
    d = ImageDraw.Draw(im)
    for n in range(20):
        d.text((155, 25 + n * 60), "Sample line", fill=0)
    d.text((50, 25), "1.", fill=0)
    d.rectangle((526, 566, 528, 568), fill=0)
    p = tmp_path / "page.png"
    im.save(p)
    lay = layout(str(p), rotate=0.0, min_height=4)
    m = strips(lay, str(tmp_path / "trim"), trim=True)
    assert len(m["strips"]) == 20
    for entry in m["strips"]:
        left, _, right, _ = entry["processed_box"]
        assert 0 < left <= 50 and 528 < right < im.width


def test_strips_tiling_pad_trim_and_scale(page, tmp_path):
    lay = layout(page, rotate=0.0, min_height=4, label="p1")
    out = tmp_path / "tiled"
    m = strips(lay, str(out), tiles=3, overlap=0.2, scale=2.0, pad=10, trim=True, board_rows=6)
    assert len(m["strips"]) == 15  # 5 lines * 3 tiles
    assert len(m["boards"]) == 3   # ceil(15 / 6)
    assert m["tiling"] == {"tiles": 3, "overlap": 0.2, "scale": 2.0, "pad": 10, "trim": True}
    line1 = [e for e in m["strips"] if e["line"] == 1]
    assert [e["tile"] for e in line1] == [1, 2, 3]
    # Adjacent tiles overlap horizontally; vertical pad expands top/bottom beyond the bare band
    assert line1[0]["processed_box"][1] == max(0, lay["lines"][0][0] - 10)
    assert line1[0]["processed_box"][3] == lay["lines"][0][1] + 10
    assert line1[0]["processed_box"][2] > line1[1]["processed_box"][0]
    im_tile = Image.open(out / line1[0]["file"])
    box = line1[0]["processed_box"]
    assert im_tile.size == (round((box[2] - box[0]) * 2.0), round((box[3] - box[1]) * 2.0))

    # Page-level trim ignores solid black scanner borders on a framed page
    fp = tmp_path / "framed.png"
    _framed_page().save(fp)
    flay = layout(str(fp), rotate=0.0, min_height=4, label="fr")
    fm = strips(flay, str(tmp_path / "ftrim"), trim=True)
    # Border occupies [0, 60) and [540, 600); text occupies [100, 500)
    assert fm["strips"][0]["processed_box"][0] >= 60
    assert fm["strips"][0]["processed_box"][2] <= 540


def test_disputed_cuts_only_disagreed_lines_blindly(page, tmp_path):
    lay = layout(page, rotate=0.0, min_height=4, label="p1")
    a = [Row(k, ["d53", "f66", "g99", "f61", "d55", "h41", "a32", "g98"]) for k in range(1, 6)]
    b = [Row(r.line, list(r.tokens)) for r in a]
    b[1].tokens[2] = "g98"   # line 2 differs at token 3
    b[4].tokens.append("x1") # line 5 has unpaired token
    cmp = compare(a, b, ("a", "b"))

    out_lines = tmp_path / "disp_lines"
    m = disputed(lay, cmp, str(out_lines), scale=2.0, tiles=2, pad=8, board_rows=4)
    assert m["disputed_lines"] == [2, 5]
    assert m["total_lines"] == 5
    assert len(m["strips"]) == 4  # 2 disputed lines * 2 tiles
    assert all(e["line"] in (2, 5) for e in m["strips"])
    manifest_text = (out_lines / "manifest.json").read_text()
    assert "g99" not in manifest_text and "g98" not in manifest_text and "x1" not in manifest_text

    # Zero disagreements produces empty manifest with no wasted crops
    out_empty = tmp_path / "disp_empty"
    me = disputed(lay, compare(a, a, ("a", "b")), str(out_empty))
    assert me["disputed_lines"] == [] and me["strips"] == [] and me["boards"] == []


def test_disputed_includes_whole_lines_missing_from_either_reader(page, tmp_path):
    lay = layout(page, rotate=0.0, min_height=4)
    a = [Row(1, ["north"]), Row(2, ["east"])]
    b = [Row(1, ["north"]), Row(5, ["west"])]
    cmp = compare(a, b, ("context", "blind"))
    m = disputed(lay, cmp, str(tmp_path / "missing"))
    assert m["disputed_lines"] == [2, 5]
    assert [entry["line"] for entry in m["strips"]] == [2, 5]


def test_disputed_rejects_out_of_range_lines_before_writing(page, tmp_path):
    lay = layout(page, rotate=0.0, min_height=4)
    cmp = compare([Row(0, ["north"]), Row(6, ["east"])], [Row(6, ["west"])])
    out = tmp_path / "invalid"
    with pytest.raises(ValueError, match=r"outside layout.*\[0, 6\]"):
        disputed(lay, cmp, str(out))
    assert not out.exists()


def test_cli_strips_tiled_and_disputed_with_labelled_passes(page, tmp_path):
    lay_path = tmp_path / "p1.layout.json"
    assert transcribe_main(["layout", page, "-o", str(lay_path), "--rotate", "0", "--min-height", "4"]) == 0
    strips_dir = tmp_path / "strips"
    assert transcribe_main(["strips", str(lay_path), "-o", str(strips_dir), "--tiles", "2", "--scale", "2", "--pad", "6", "--trim"]) == 0
    assert len(json.loads((strips_dir / "manifest.json").read_text())["strips"]) == 10

    pa = tmp_path / "a.txt"
    pb = tmp_path / "b.txt"
    cmp_path = tmp_path / "cmp.json"
    # Labelled passes skipping lines 1, 2, 4 -> disagreement on L03 must map to layout line 3
    pa.write_text("L03 | t1 t2 t3 t4\nL05 | t1 t2 t3 t4\n")
    pb.write_text("L03 | t1 XX t3 t4\nL05 | t1 t2 t3 t4\n")
    assert transcribe_main(["compare", str(pa), str(pb), "-o", str(cmp_path)]) == 0
    disp_dir = tmp_path / "disp"
    assert transcribe_main(["disputed", str(lay_path), str(cmp_path), "-o", str(disp_dir), "--scale", "3", "--pad", "6"]) == 0
    dm = json.loads((disp_dir / "manifest.json").read_text())
    assert dm["disputed_lines"] == [3] and len(dm["strips"]) == 1 and dm["strips"][0]["line"] == 3
