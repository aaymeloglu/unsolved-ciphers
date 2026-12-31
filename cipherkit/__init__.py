"""Shared pieces for the solvers in this repo. See cipherkit/README.md."""

from .align import Assignment, align_rows, apply, holdout, read_tsv, literal_crib_scan
from .anneal import anneal, climb, frequency_init, restarts
from .grades import GRADES, Reading, apply_key, check_grade, counts, grade_token, render, summary_line
from .controls import (
    homophonic_control,
    key_recovery,
    matched_control,
    mono_control,
    permutation_z,
    permutation_z_key,
    sample_plaintext,
    spaced_control,
)
from .homophonic import NgramModel, solve
from .lm import BackoffCharLM, CharLM, InterpolatedCharLM, WordLM, cached
from .normalize import (
    BASE_FOLDS,
    EARLY_MODERN_FOLDS,
    GERMAN_FOLDS,
    LATIN,
    normalize,
    strip_gutenberg,
)
from .segment import Segmenter
from .syllabic import SyllableModel, cut, solve_syllabic, syllables
from .shifted import MEXICAN_ROWS, row_key, solve_rows
from .tokens import Token, cipher_tokens, parse, segments, symbol_counts, transformation_report

__all__ = [
    "Assignment", "align_rows", "apply", "holdout", "read_tsv", "literal_crib_scan",
    "anneal", "climb", "frequency_init", "restarts",
    "homophonic_control", "key_recovery", "matched_control", "mono_control",
    "permutation_z", "permutation_z_key", "sample_plaintext", "spaced_control",
    "GRADES", "Reading", "apply_key", "check_grade", "counts", "grade_token", "render", "summary_line",
    "BackoffCharLM", "CharLM", "InterpolatedCharLM", "WordLM", "cached",
    "BASE_FOLDS", "EARLY_MODERN_FOLDS", "GERMAN_FOLDS", "LATIN", "normalize", "strip_gutenberg",
    "Segmenter",
    "SyllableModel", "cut", "solve_syllabic", "syllables",
    "NgramModel", "solve", "MEXICAN_ROWS", "row_key", "solve_rows",
    "Token", "cipher_tokens", "parse", "segments", "symbol_counts", "transformation_report",
]
