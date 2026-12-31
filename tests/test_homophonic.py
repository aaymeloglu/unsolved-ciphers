import random

import pytest

from cipherkit import LATIN, NgramModel, homophonic_control, row_key, sample_plaintext, solve, solve_rows


@pytest.fixture(scope="module")
def model(english_text):
    return NgramModel(english_text[: int(len(english_text) * 0.8)].replace(" ", ""), alphabet=LATIN)


def accuracy(a, b):
    return sum(x == y for x, y in zip(a, b, strict=True)) / len(b)


@pytest.mark.parametrize("seed", range(3))
def test_reads_a_homophonic_text(model, english_tail, seed):
    pt = sample_plaintext(english_tail.replace(" ", ""), 600, seed=seed)
    tokens, _ = homophonic_control(pt, n_symbols=45, seed=seed)
    found = solve([tokens], model, restarts=24)
    assert found[0].score >= found[-1].score
    assert accuracy(found[0].decode(tokens), pt) >= 0.9


def test_c_score_equals_python_score_over_several_runs(model, english_tail):
    pt = sample_plaintext(english_tail.replace(" ", ""), 300, seed=2)
    tokens, _ = homophonic_control(pt, n_symbols=40, seed=2)
    runs = [tokens[:7], tokens[7:10], tokens[10:]]  # the middle run is too short for a window
    best = solve(runs, model, restarts=2, sweeps=30)[0]
    assert best.score == pytest.approx(model.score(*(best.decode(r) for r in runs)), rel=1e-4)


def test_score_prefers_text_to_repeated_common_letters(model, english_tail):
    pt = sample_plaintext(english_tail.replace(" ", ""), 200, seed=1)
    assert model.score(pt) > model.score(("thethere" * 30)[:200])


def test_fixed_values_hold_and_results_repeat(model, english_tail):
    pt = sample_plaintext(english_tail.replace(" ", ""), 200, seed=4)
    tokens, _ = homophonic_control(pt, n_symbols=30, seed=4)
    runs = [solve([tokens], model, fixed={tokens[0]: "q"}, restarts=4, sweeps=20, seed=9, workers=w) for w in (1, 4)]
    assert runs[0] == runs[1]
    assert all(s.key[tokens[0]] == "q" for s in runs[0])


def test_flat_token_list_is_rejected(model):
    with pytest.raises(ValueError):
        solve(["a", "b", "c", "d", "e", "f"], model)


def test_shifted_rows_recovers_the_starting_letters(model, english_tail):
    pt = sample_plaintext(english_tail.replace(" ", ""), 150, seed=5)
    signs: dict[str, list[str]] = {}
    for sign, letter in row_key("ohqt", LATIN).items():
        signs.setdefault(letter, []).append(sign)
    rnd = random.Random(5)
    tokens = [rnd.choice(signs[c]) for c in pt]
    best, second = solve_rows([tokens[:60], tokens[60:]], model, top=2)
    assert best.starts == "ohqt" and best.decode(tokens) == pt
    assert best.score > second.score


def test_mexican_table_wraps_and_ends_at_00():
    key = row_key("ohqt", LATIN)
    assert len(key) == 100
    assert (key["01"], key["13"], key["27"], key["00"]) == ("o", "a", "h", "o")


def test_sign_outside_the_rows_is_an_error(model):
    with pytest.raises(ValueError, match="in no row"):
        solve_rows([["01", "02", "03", "04", "101"]], model)
