import hashlib

import pytest

from cipherkit.keyread import Stale, check

KEY = "code\tvalue\n10\td\n11\te\n12\tr\n13\tm\n20\twie\n21\tund\n30\tx\n31\tx\n"


def folder(tmp_path, transcription, edits, words, corrections=None):
    (tmp_path / "transcription.txt").write_text(transcription)
    (tmp_path / "key.tsv").write_text(KEY)
    (tmp_path / "edits.tsv").write_text(edits)
    (tmp_path / "words.txt").write_text(words)
    if corrections:
        (tmp_path / "key-corrections.tsv").write_text(corrections)
    return tmp_path, hashlib.sha256(transcription.encode()).hexdigest()


def test_slip_inside_a_word_counts_as_read(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.31.12 21\n", "R01\t2\t31\t11\tslip\tx > e\n", "~der und\n")
    _, counts = check(here, h)
    assert (counts["cipher_words"], counts["holes"], counts["words_read_only_with_a_slip_edit"]) == (2, 0, 1)
    assert counts["read_share_slips_counted_as_read"] == 1.0


def test_whole_word_slip_is_refused(tmp_path):
    here, h = folder(tmp_path, "R01 | 30.10.11.12\n", "R01\t1\t30\t20\tslip\tx > wie\n", "~wie der\n")
    with pytest.raises(Stale, match="whole-word slip"):
        check(here, h)


def test_whole_word_group_inside_a_longer_word_is_allowed(tmp_path):
    here, h = folder(tmp_path, "R01 | 30.10.11.12\n", "R01\t1\t30\t20\tslip\tx > wie\n", "~wieder\n")
    _, counts = check(here, h)
    assert counts["words_read_only_with_a_slip_edit"] == 1


def test_tilde_word_needs_a_slip_and_a_slip_needs_a_mark(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.11.12 21\n", "", "~der und\n")
    with pytest.raises(Stale, match="holds no slip edit"):
        check(here, h)
    here, h = folder(tmp_path, "R01 | 10.31.12 21\n", "R01\t2\t31\t11\tslip\tx > e\n", "der und\n")
    with pytest.raises(Stale, match="neither"):
        check(here, h)


def test_a_hole_is_shown_as_the_key_gives_it(tmp_path):
    here, h = folder(tmp_path, "R01 | 30 10.11.12\n", "", "?x der\n")
    _, counts = check(here, h)
    assert (counts["holes"], counts["read_share_slips_counted_as_read"]) == (1, 0.5)


def test_key_corrections_must_name_the_value_they_replace(tmp_path):
    here, h = folder(tmp_path, "R01 | 20\n", "", "und\n", "20\tund\twie\treason\n")
    assert check(here, h)[1]["cipher_words"] == 1
    here, h = folder(tmp_path, "R01 | 20\n", "", "und\n", "20\tund\twir\treason\n")
    with pytest.raises(Stale, match="key-corrections"):
        check(here, h)


def test_frozen_text_and_edit_rules(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.11/30.12\n", "R01\t2\t11\t13\talt\tnot offered\n", "dmr\n")
    with pytest.raises(Stale, match="not a reader's alternative"):
        check(here, h)
    with pytest.raises(Stale, match="frozen"):
        check(here, "0" * 64)


def test_a_second_reading_makes_the_word_a_hole(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.31/11.12 21\n", "R01\t2\t31\t11\talt\treader B second\n", "^der und\n")
    _, counts = check(here, h, probable=True)
    assert (counts["cipher_words"], counts["holes"], counts["words_read_only_with_a_second_reading"]) == (2, 1, 1)
    assert (counts["read_share_slips_counted_as_read"], counts["read_share_second_readings_counted_as_read"]) == (0.5, 1.0)


def test_a_second_reading_needs_its_mark_and_the_mark_a_second_reading(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.31/11.12 21\n", "R01\t2\t31\t11\talt\treader B second\n", "der und\n")
    with pytest.raises(Stale, match="second reading"):
        check(here, h, probable=True)
    assert check(here, h)[1]["holes"] == 0  # folders counted before the rule keep their figure
    here, h = folder(tmp_path, "R01 | 10.11.12 21\n", "", "^der und\n")
    with pytest.raises(Stale, match="holds no second reading"):
        check(here, h, probable=True)
    with pytest.raises(Stale, match="does not ask"):
        check(here, h)


def test_an_unreadable_group_makes_its_word_a_hole(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.?.12 21\n", "", "?d_r und\n")
    dec, counts = check(here, h)
    assert "d_r" in dec and counts["holes"] == 1
    here, h = folder(tmp_path, "R01 | 10.?.12 21\n", "", "d_r und\n")
    with pytest.raises(Stale, match="could not be read"):
        check(here, h)


def test_a_group_the_key_has_no_value_for_is_a_blank_in_a_hole(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.999.12 21\n", "", "?d_r und\n")
    dec, counts = check(here, h, probable=True)
    assert "d_r" in dec and counts["holes"] == 1
    with pytest.raises(Stale, match="no value in the key"):   # folders without the probable rule keep the old refusal
        check(here, h)


def test_a_persons_check_moves_a_second_reading_to_read(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.31/11.12 21\n", "R01\t2\t31\t11\tperson\tsign-check.tsv\n", "der und\n")
    _, counts = check(here, h, probable=True)
    assert (counts["holes"], counts["edits_person"], counts["edits_alt"]) == (0, 1, 0)


def test_a_persons_check_cannot_bring_in_a_new_reading(tmp_path):
    here, h = folder(tmp_path, "R01 | 10.31/30.12 21\n", "R01\t2\t31\t11\tperson\tnot offered\n", "der und\n")
    with pytest.raises(Stale, match="not a reader's alternative"):
        check(here, h, probable=True)
