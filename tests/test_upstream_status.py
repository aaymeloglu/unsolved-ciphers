"""Shelfmark matching for the catalogue sweep's Cyphersolver status table."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "catalogue"))
import upstream_status as us  # noqa: E402


def test_simancas_marks_match_in_both_spellings():
    ours = us.pares_keys("EST,LEG,1416,218")
    assert ours <= us.pares_keys("Archivo General de Simancas, Estado, leg. 1416, no. 218 (PARES 3579162)")
    assert ours <= us.pares_keys("AGS Estado 1416,218-221")
    assert not ours & us.pares_keys("AGS Estado 1416,219")


def test_patronato_pieces_are_kept_apart():
    assert us.pares_keys("PTR,LEG,2,86,2") != us.pares_keys("PTR,LEG,2,86,3")


def test_bundles_are_recognised():
    assert us.is_bundle("SANTA CRUZ,C.51,D.156-180")
    assert not us.is_bundle("SANTA CRUZ,C.51,D.156")
    assert us.pares_keys("SANTA CRUZ,C.51,D.156-180") >= us.pares_keys("AHNOB, SANTA CRUZ,C.51,D.159")


def test_bne_item_covers_its_parent_but_not_the_volume():
    assert us.bne_key("MSS/20212/29") in us.bne_keys("Madrid, BNE, MSS/20212/29/1 (bdh0000172694)")
    assert us.bne_key("MSS/1869/17") not in us.bne_keys("BNE, Mss/1869")


def test_state_prefers_the_audit_then_the_profile():
    assert us.doc_state("partial", {"read": "read"}, "") == "part"
    assert us.doc_state(None, {"read": "not read"}, "read with known key") == "not-read"
    assert us.doc_state(None, {}, "read with known key") == "covered"
    assert us.doc_state(None, {}, "not solved") == "not-read"


def test_queue_rows_left_undeciphered_are_not_counted_as_covered():
    assert us.queue_state("Non-decrypted") == "not-read"
    assert us.queue_state("N/A (no cipher)") == "no-target"
    assert us.queue_state("Decrypted (at the time)") == "covered"


def test_only_short_record_ranges_are_expanded():
    assert ("DECODE", "986") in us.decode_ranges("Balbases to Fuenmayor, DECODE R985-R998")
    assert not us.decode_ranges("Kurz to Trauttmansdorff, DECODE R3811-R4736")


def test_a_capital_legajo_is_read():
    assert ("EST", "1418", 15) in us.pares_keys("AGS, Estado, Legajo 1418, 15")
