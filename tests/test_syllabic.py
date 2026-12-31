import collections
import random

import pytest

from cipherkit import SyllableModel, cut, solve_syllabic, syllables


@pytest.fixture(scope="module")
def parts(english_text):
    at = int(len(english_text) * 0.8)
    return english_text[:at], english_text[at:]


@pytest.fixture(scope="module")
def model(parts):
    return SyllableModel(parts[0], syllables(parts[0], ("CV",), 30))


def encipher(units, model, seed):
    """Four signs per vowel, two per consonant, one per syllable."""
    rnd = random.Random(seed)
    signs = [f"{u}/{rnd.randrange(1 if len(u) > 1 else 4 if u in 'aeiou' else 2)}" for u in units]
    names = sorted(set(signs))
    rnd.shuffle(names)
    return [names.index(s) for s in signs]


def right(solution, tokens, units):
    return sum(solution.key[t] == u for t, u in zip(tokens, units, strict=True)) / len(units)


def test_cut_takes_the_longest_unit_and_keeps_every_letter():
    assert cut("the dog", ["he", "do", "the", "ed"]) == ["the", "do", "g"]
    assert cut("the dog", ["ed"], across=True) == ["t", "h", "ed", "o", "g"]
    for across in (False, True):
        pieces = cut("the dog ran home", ["he", "do", "ed", "ra"], "random", across, seed=3)
        assert "".join(pieces) == "thedogranhome"
    assert cut("the dog", ["he"], "random", seed=1) in (["t", "h", "e", "d", "o", "g"], ["t", "he", "d", "o", "g"])


def test_syllables_have_the_shape_asked_for():
    found = syllables("quel est ce bruit", ("CV",))
    assert "que" in found and "ce" in found and "ue" in found and "el" not in found


def test_share_gives_common_units_more_signs_and_obeys_caps(model):
    signs = collections.Counter(model.share(90))
    assert sum(signs.values()) == 90 and signs["e"] > signs["g"]
    capped = collections.Counter(model.share(70, {"vowel": 3, "syllable": 1}))
    assert max(capped[v] for v in "aeiou") == 3 and max(n for u, n in capped.items() if len(u) > 1) == 1


@pytest.mark.parametrize("seed", range(2))
def test_reads_a_syllabic_cipher(model, parts, seed):
    at = random.Random(seed).randrange(len(parts[1]) - 6000)
    units = cut(parts[1][at : at + 6000], [u for u in model.units if len(u) > 1])[:2200]
    tokens = encipher(units, model, seed)
    found = solve_syllabic([tokens], model, reassign=5, restarts=24, sweeps=60)
    assert found[0].score >= found[-1].score
    assert right(found[0], tokens, units) >= 0.8


def test_c_score_equals_python_score_over_several_runs(model, parts):
    units = cut(parts[1][:1500], [u for u in model.units if len(u) > 1])[:400]
    tokens = encipher(units, model, 1)
    runs = [tokens[:5], tokens[5:8], tokens[8:]]  # the middle run is too short for a window
    best = solve_syllabic(runs, model, reassign=2, restarts=2, sweeps=10)[0]
    assert best.score == pytest.approx(model.score(*([best.key[t] for t in r] for r in runs)), rel=1e-6)


def test_fixed_values_hold_and_results_repeat(model, parts):
    units = cut(parts[1][:1500], [u for u in model.units if len(u) > 1])[:300]
    tokens = encipher(units, model, 2)
    fixed = {tokens[0]: "z", tokens[1]: "e"}
    a = solve_syllabic([tokens], model, fixed=fixed, reassign=3, restarts=3, sweeps=8, seed=5)
    b = solve_syllabic([tokens], model, fixed=fixed, reassign=3, restarts=3, sweeps=8, seed=5)
    assert a == b and all(s.key[tokens[0]] == "z" for s in a)


def test_swaps_alone_keep_the_number_of_signs_per_unit(model, parts):
    tokens = encipher(cut(parts[1][:1500], [u for u in model.units if len(u) > 1])[:300], model, 3)
    values = model.share(len(set(tokens)))
    best = solve_syllabic([tokens], model, values=values, restarts=2, sweeps=8)[0]
    assert sorted(best.key.values()) == sorted(values)


def test_bad_input_is_refused(model):
    with pytest.raises(ValueError, match="no run has"):
        solve_syllabic([[1, 2, 3]], model)
    with pytest.raises(ValueError, match="values for"):
        solve_syllabic([[1, 2, 3, 4]], model, values=["e"])
