# cipherkit

The pieces every solver in this repo needs, written once. Before this package the research
folder held 140 scripts with the same add-0.5 quadgram scorer copied 13 times and the same
annealing loop 7 times, and matched controls were run on about half the targets.

Python 3.12, managed by uv; Pillow is the one dependency. `homophonic`, `syllabic` and `shifted` also need a C
compiler (`cc`), which builds `_search.c` on first use into `~/.cache/cipherkit`.

## Modules

[Scoring diagnostics, source rejection evidence, and corpus coverage](DIAGNOSTICS.md)
document the checks added after the Debosnys investigation, including a real-data replay.

| Module | What it gives you |
|---|---|
| `diagnostics` | `perturbation_report`: change one symbol assignment at a time from a known key; count higher-scoring mistakes, ties, and lower scores, with optional singleton-only diagnosis. |
| `evidence` | `rejection_record`: input-bound length and repeated-glyph contradictions for a fixed nonempty string model. `verify_rejection` independently checks witnesses; JSONL verification CLI. Limits and absent contradictions are inconclusive. |
| `coverage` | `coverage_report`: token, row and window lookup coverage; missing words ranked by windows a correction would recover. JSON CLI. |
| `normalize` | `normalize(text, alphabet, folds, keep_spaces)` so the model and the decipherment share one alphabet. Folds run before accent stripping (ä to ae, not a). `GERMAN_FOLDS`, `EARLY_MODERN_FOLDS` (j to i, v to u). `strip_gutenberg`. |
| `lm` | `CharLM` (order-n, add-alpha, log10, cached; `score`, `score_words`, `per_window`). `WordLM` (unigram + bigram, character backoff for unseen words). `BackoffCharLM` (stupid backoff, for scoring a single unseen word). `cached(path, build, loader)` to build once per target. Optional `InterpolatedCharLM` provides normalized conditional interpolation with input-stamped JSON caches. |
| `segment` | `Segmenter(text, order, oov, min_count, max_word)`: score a letter string by its best split into corpus words, with an order-n character fallback for unseen words. `score`, `segment`, `score_chunks` (any non-letter such as a `#` word-sign breaks a chunk), `from_corpus(lang)`. The Moray scorer; for ciphers that keep their word gaps. |
| `anneal` | `anneal(symbols, values, score, fixed=, bijective=, iters=, t0=, t1=, seed=, init=)` over a plain dict. `frequency_init` for a ranked homophonic start. `climb` for a greedy finish. `restarts(run, seeds, workers)` for several seeds in parallel. |
| `homophonic` | `solve(runs, NgramModel(corpus), fixed=, restarts=)`: the search to use for homophonic substitution from the ciphertext alone. Compiled C, about a second for a short letter. `NgramModel.score` is its score in Python. See "A homophonic solve" below. |
| `syllabic` | `solve_syllabic(runs, SyllableModel(corpus, syllables(corpus, ("CV",))), reassign=)`: the same for ciphers whose signs stand for letters and syllables. See [below](#syllabic-ciphers). |
| `shifted` | `solve_rows(runs, model)`: tries every key of a table whose rows each run through the alphabet from their own starting letter. `MEXICAN_ROWS` is the four-row table of Mexican telegrams of about 1912-1932 (456,976 keys, under a second). |
| `controls` | `matched_control(corpus, target_tokens, design)` builds a synthetic cipher of the same length and symbol count. `mono_control`, `homophonic_control` (homophones apportioned by letter frequency), `spaced_control` (word gaps kept as tokens, whole words replaced by a sign). `key_recovery(found, true, weights)`. Two permutation tests with different nulls: `permutation_z(score, tokens, n)` shuffles the tokens (is the order informative under this key?); `permutation_z_key(score, key, tokens, n, fixed=)` shuffles the key's values among its glyphs (is this key better than a relabelling of the same glyphs?). |
| `align` | Known plaintext to key. `read_tsv(path)` loads rows of `id`, `cipher` (space-separated units), `plain`, `evidence`; `align_rows(rows, fold=)` pairs one unit with one letter and returns per-symbol `Assignment`s (majority letter, every occurrence as `A01:3`, every disagreement in `conflicts`); `holdout(rows, key, fold=)` scores rows the key never saw; `apply(units, key)`. `literal_crib_scan(units, plaintext)` checks all one-letter placements and reports conflict witnesses. |
| `tokens` | `parse(text, style)` for the four transcription formats we produce (`groups`, `mixed`, `annotated`, `letters`); `cipher_tokens`, `segments(gaps=...)`, `symbol_counts`, and `transformation_report` for a position-preserving relabelling ledger. |
| `transcribe` | The transcription workflow as commands: `layout` (deskew by ink-profile variance, find line bands; `--crop auto` finds the paper inside a dark photograph frame, `--flatten` removes its illumination gradient, `--slabs N` deskews a curled sheet in N pieces), `strips` (one PNG per line or `--tiles N` overlapping horizontal tiles with `--scale`, `--pad` for ascenders/descenders, and border-ignoring `--trim`, labelled boards, manifest with source SHA-256 and boxes), `disputed` (blind adjudication pack of only the disagreed lines from `compare.json`, with no candidate readings), `gaps` (word gaps in one line strip as column ranges), `compare` (align two passes token by token, supports labelled rows `L05:` / `R14 |`), `consensus` (third pass with `{a/b}` at disagreements), `review` (self-contained HTML with strip, chips, key values, disputed highlights). |
| `grades` | The CONVENTIONS grade vocabulary: `GRADES` (H, C, S, M, I), `Reading(token, value, grade, basis)`, `grade_token` and `apply_key` over a key of the moray `key.json` shape (a token absent from the key reads `?` at grade M), `counts` (always all five grades; rejects any other label), `render` (bare for H, C, S; `(value)` for M; `[value]` for I), `summary_line`. |
| `corpora` | `RECIPES` of Gutenberg and Internet Archive sources per language (en, fr, it, de, es, la, sco, nl), `fetch(lang)`, `text(lang)`, `describe(lang)`, `clean_ocr`. See "Period corpora" below. |

## Source preservation, literal cribs and optional interpolation

Use explicit `groups` parsing for glyph labels. Auto-detection is a convenience
for other formats, not a guarantee that unfamiliar glyph notation is preserved.
The parser keeps superscripts, attached dots and case; proposed mergers should
be separate, auditable transformations. Gap labels are explicit and remain in
the parsed source even when they interrupt scoring:

```python
from cipherkit import parse, segments, transformation_report, literal_crib_scan

tokens = parse("ax a^y [gap] B^v Bo B:", style="groups")
chunks = segments(tokens, gaps={"[gap]"})
assert chunks == [["ax", "a^y"], ["B^v", "Bo", "B:"]]
ledger = transformation_report(["ax", "a^y"], ["ax", "ax"])
assert ledger["mergers"] == {"ax": ["a^y", "ax"]}

scan = literal_crib_scan(["X", "A", "A"], "ab")
assert scan["exact_offsets"] == [0]
assert scan["windows"][1]["witness"]["offsets"] == [1, 2]
```

The transformation ledger records zero-based positions, both ordered-input hashes
and every many-to-one merger, including collisions with unchanged labels. It
rejects length changes and empty labels; insertions/deletions require a separate
alignment. A ledger documents a transformation, not its historical correctness.

The crib scan permits homophones but requires each repeated symbol to stand for
one consistent letter. All characters are literal; normalize the plaintext
explicitly if appropriate. `None` consumes one unknown glyph position without
an equality constraint. It is not a null or an unknown-length gap; scan separate
chunks across those boundaries. An exact placement establishes only a locally
consistent assignment. Negative results concern this literal spelling under
this specific model, not ciphers with word codes, nulls or transcription errors.
Each failed window includes a conflicting pair of absolute token positions.

`InterpolatedCharLM` is an additional conditional model; existing defaults and
solvers are unchanged. It interpolates observed successor counts with shorter
contexts, falling back to add-alpha unigrams. Every next-character distribution
is normalized, including unseen contexts. Alphabet and already-normalized text
are explicit; unsupported characters raise an error instead of disappearing.

```python
from cipherkit import InterpolatedCharLM

lm = InterpolatedCharLM.cached_from_text(
    "corpora/example-interpolated.json", "ababa", alphabet="abc", order=4,
)
assert abs(sum(10 ** lm.logp("abc" + c) for c in "abc") - 1) < 1e-12
score = sum(lm.score(chunk) for chunk in ["aba", "cab"])
```

`logp(gram)` is log10 P(last character | prefix), for lengths 1 through `order`.
`score(text)` includes shorter starting contexts. For parity with a fixed-window
C scorer that omits starting positions, sum `logp` only over full-length windows.
Score separated chunks independently; do not join across missing text. JSON
`save`/`load` preserves the model. `cached_from_text` rebuilds when the training
text hash, alphabet (including order), model order, alpha or cache version changes.
The older generic `cached` helper remains existence-only.

### Validation and limits

The Ferdinand round-3 replay on 6 October 2026 verified the shared code against
separately stored research, without adding images or model binaries to this repo:

| Check | Result |
|---|---|
| Source transformation ledger | 537 changed positions of 3,136; 336 labels become 105 |
| Four literal cribs on two transcriptions | Same windows, exact placements and five best conflict counts as the saved scans |
| Conditional probability table | All 194,481 values equal the experimental interpolated table |
| Same 744-letter synthetic control | Original and interpolated models both recover 97.715% in seven of eight saved runs; eighth fails under both |
| Known-key single-symbol diagnostic | 21 original / 20 interpolated incorrect alternatives outscore truth, out of 1,180; six symbols affected under each |

This is a parity check and a limited comparison, not proof of a stronger general
solver. The control has clean letter homophony and does not model the target's
unknown codes, nulls or transcription errors. The original comparison model is
Ferdinand's local conditional add-0.1 scorer, not shared `CharLM` or `BackoffCharLM`.
The latter shared models were not benchmarked against this new option.

Public tests use synthetic labels and the existing public English corpus fixture.
They cover conflict counts against exhaustive pair enumeration, normalized
conditional distributions, held-out text versus shuffle, source preservation,
short/empty inputs and cache invalidation. The optional real-data replay needs
the trusted local research directory and its exact normalized training text:

```sh
python tools/check_ferdinand_round3.py /path/to/ferdinand-1498 \
  --training-text /path/to/normalized-training.txt --output /tmp/ferdinand-replay.json
```

That replay reads legacy local model pickles, so its inputs must be trusted.
It does not rerun annealing or fetch sources. Failed variable-length/syllabic
experiments are not part of the shared API; no decipherment is claimed.

## Grading a reading

Every decoder grades each group it reads and its README gives the counts (CONVENTIONS section 1).
The vocabulary lives in one place so a folder cannot invent a sixth grade or spell M three ways.

```python
from cipherkit import Reading, apply_key, counts, render, summary_line

key = {"A": {"value": "a", "grade": "S", "from": "remane, haill"},
       "Z2": {"value": "[the]", "grade": "S"}}
rs = apply_key(["A", "Z2", "Q"], key)        # Q is not in the key: Reading("Q", "?", "M")
rs.append(Reading("31005", "an", "I", "digit repair"))
print(render(rs))                             # a[the](?)[an]
print(summary_line(counts(rs)))               # 0 H, 0 C, 2 S, 1 M, 1 I
```

`counts` raises on a label outside H, C, S, M, I, so a decoder that still carries a "not graded"
bucket fails at the tally rather than in the README.

## A homophonic solve, end to end

```python
from cipherkit import *
from cipherkit.corpora import text

corpus = normalize(text("fr"), folds=EARLY_MODERN_FOLDS)
model = NgramModel(corpus)
runs = [cipher_tokens(parse(line)) for line in open("ciphertext.txt")]  # split at clear text and gaps
toks = [t for r in runs for t in r]

# 1. Can the solver read a control of this shape at all? If not, stop here.
ctl, ctl_key, plain = matched_control(corpus, toks, design="homophonic", seed=0)
print("control recovery", key_recovery(solve([ctl], model)[0].key, ctl_key, symbol_counts(parse(" ".join(ctl)))))

# 2. The target, with whatever the archive already fixed (a crib, or entries from a surviving key).
found = solve(runs, model, fixed={"31214": "b"}, restarts=256)
best = found[0]
print([round(s.score, 1) for s in found[:5]], [best.decode(r) for r in runs])

# 3. Is the reading better than chance? Two nulls, two questions; say which one you report.
#    Token shuffle: is the order of the text informative under this key?
print(permutation_z(lambda seq: model.score("".join(best.key[t] for t in seq)), toks, n=1000))
#    Key shuffle: is this key better than a relabelling of the same glyphs? (word-signs and
#    `fixed` symbols keep their values)
print(permutation_z_key(lambda m: model.score("".join(m[t] for t in toks)), best.key, toks, n=1000))
```

Neither shuffle repeats the search. Also run `solve` on the shuffled tokens: a wrong key for a short
text can still score well, and that run shows how well.

### Why this score, and how short a text it reads

The score is the mean of log(1 + corpus count) over 5-letter windows, divided by the index of
coincidence of the decoded text. An n-gram score alone rewards a key that turns nearly every sign
into e, s, n or t, and the reading collapses. Dividing by the index of coincidence charges for that.
The score is the one in [CTTS](https://github.com/CrypToolProject/CTTS) (George Lasry, Apache 2.0);
the code here is our own.

Compared on 31 Dec 2026, share of letters right in the best-scoring result, models trained on other text:

| Controls | `anneal` with a quadgram `CharLM` | `solve` | CTTS, 5-letter groups |
|---|---|---|---|
| 360 signs, 45 symbols (nine: French, Italian, Spanish) | 0.04 to 0.53 | 0.96 to 0.99 | 0.87 to 0.98 |
| 207 signs, 34 symbols (three, French) | 0.22 to 0.32 | 0.95 to 1.00 | 0.43 to 0.98 |
| 186 signs, 46 symbols (three, French) | not run | 0.95, 0.95, 0.22 | 0.13, 0.27, 0.22 |
| Forster 1644, 207 signs, word gaps dropped | not run | 0.98 | 0.99 |

CTTS had 12 seconds for each text (20 in the third row, 6 for Forster), using its own corpora.

How many of eight passages come out at least 80% right, by signs per symbol
(`tools/bench_homophonic.py`):

| Signs | French: 6 | 5 | 4 | 3 | Italian: 6 | 5 | 4 | 3 |
|---|---|---|---|---|---|---|---|---|
| 100 | 3/3 | 8/8 | 5/8 | 4/8 | 3/3 | 7/8 | 8/8 | 3/8 |
| 150 | 7/8 | 6/8 | 6/8 | 1/8 | 8/8 | 8/8 | 8/8 | 3/8 |
| 200 | 7/8 | 8/8 | 4/8 | 0/8 | 8/8 | 8/8 | 7/8 | 0/8 |
| 300 | 7/8 | 6/8 | 3/8 | 1/8 | 8/8 | 8/8 | 2/8 | 0/8 |
| 500 | 8/8 | 7/8 | 2/8 | 0/8 | 8/8 | 7/8 | 0/8 | 0/8 |

(At 100 signs and six per symbol, only three passages have few enough different letters.)

These controls are clean: one sign, one letter. With 5% of the signs miscopied, three Italian texts of
300 signs and 45 symbols still came out 0.91 to 0.96 right.

A real case: from our transcription of Cocquet's letter of 1616 (185 signs, 46 shapes, some of them
syllables, words, nulls or a doubling sign), `solve` recovers 138 of the 200 letters given by the
surviving key sheet. It scores 253; the same signs shuffled three times score 210 to 221.

### The two shuffles

The token shuffle is the right test for a claimed *text*: it asks whether the real order
scores above the same letters in any order, and a homophonic key that maps everything to
common letters still fails it. The key shuffle is the right test for a claimed *key* found by
search: it asks whether this assignment beats the other assignments of the same values to
the same glyphs, which is what an annealer was competing against. A word-divided cipher
scored by `Segmenter.score_chunks` needs the key shuffle, because shuffling the tokens also
destroys the word gaps. The two z values are not comparable with each other.

## Syllabic ciphers

```python
plain = normalize(text("es"), folds=EARLY_MODERN_FOLDS, keep_spaces=True)
model = SyllableModel(plain, syllables(plain, ("CV",), 70))          # scheme="random", across=True for free cutting
best = solve_syllabic([tokens], model, reassign=8, restarts=32, sweeps=60)
print("-".join(best[0].key[t] for t in tokens))
```

The method is from Lasry, Waldispühl and Megyesi, [Deciphering Historical Syllabic
Ciphers](https://dspace.ut.ee/items/76b22b8e-5ae1-41a6-8b15-8b2527b9762e) (HistoCrypt 2024): cut the corpus into the
units the cipher is thought to have, count runs of four units, and swap the values of two signs at a
time. `reassign` is added here: in the last sweeps a sign may take any value, which corrects a wrong
guess at the number of signs per letter. On French controls it raised the share of signs right from
about 0.84 to 0.96.

**A real cipher.** `tools/bench_syllabic.py` gives it the signs of Mendoza's letters of 1580 and compares
the result with the published key. With each raised final consonant counted as a sign of its own, six
passages of 1,450 and 2,900 signs (145 to 194 different) came out 87% to 91% right, at 2.9 to 4.5 times
the score of the same signs shuffled. With the raised consonants left on their signs there are 357 to
381 different signs in 2,900, and at best 25% came out right. So look for marks that repeat over many signs, and split them off.

**Synthetic ciphers** of 2,917 signs, 142 to 237 of them different, most with 40 word signs (31 Dec 2026):

| What was wrong | Signs right |
|---|---|
| nothing (French, five passages) | 0.93 to 0.97 |
| words cut freely, model cuts the longest syllable | 0.00 to 0.78 |
| words cut into the longest syllable, model cuts freely | 0.00 to 0.95 |
| 20% filler signs (English, French) | 0.90 to 0.95 |
| 30% filler signs | 0.62 to 0.73 |
| the 150 commonest words as signs, a fifth of the text | 0.97 to 0.99 |
| 15% of signs miscopied | 0.77 to 0.83 |

So run both ways of cutting. The language must be right too. Failed runs on text that is a real cipher
can still score 1.1 to 2 times shuffled, so a good ratio is not a reading: several restarts have to
end on the same key, and the text has to read.

## Shifted rows

```python
model = NgramModel(normalize(text("es")), alphabet=LATIN)
for k in solve_rows(runs, model):
    print(round(k.score, 1), k.starts, [k.decode(r) for r in runs])
```

Checked on 31 Dec 2026 against 19 telegrams of 1916-1920 whose keys are published at Cyphersolver
(30 to 491 signs). The first result was the published key for 12. For five more only the fourth letter
differed: the row 79-00 is little used, so its start can be a tie. Two telegrams, of 30 and 45 signs,
were not read. On synthetic Spanish, texts of 50 signs or more came out whole in 59 of 60 cases, and
texts of 25 signs in 15 of 20.

## A known-plaintext solve

When a draft, a printed decipherment or an attached key gives the plaintext (grade C), the work
is alignment, not search. Ferdinand 1635 is this shape: the R954 draft against the R1889 units.

```python
from cipherkit import align_rows, apply, holdout, read_tsv
fold = lambda s: s.replace("v", "u")  # u/v folding is the caller's declared choice, never the cipher's
key = {s: a.plain for s, a in align_rows(read_tsv("training-alignment.tsv"), fold=fold).items()}
print(holdout(read_tsv("heldout-1635.tsv"), key, fold=fold))  # positions, agree, mismatches
print(apply("10 h 8 m c 22 n".split(), key))  # hiberna
```

Keep `conflicts` in the README's evidence table: a symbol that met two letters is a transcription
question or a homophone, and the majority vote is only a default.

## A spaced solve

When the cipher keeps its word gaps (Moray 1568, Forster 1644), score each gap-delimited chunk
by its best segmentation into corpus words instead of by a character model. Word-signs are
substituted in as `#` and end a chunk.

```python
from cipherkit import Segmenter, anneal

seg = Segmenter.from_corpus("sco")
chunks = [["Xs", "M", "N"], ["Z2", "o", "V"]]  # glyphs between gaps, from the transcription
fixed = {"Z2": "#"}  # a word-sign

def score(m):
    return seg.score_chunks(["".join(m[t] for t in c) for c in chunks])

key, best = anneal(sorted({t for c in chunks for t in c}), "abcdefghiklmnopqrstuvwy", score, fixed=fixed)
print(seg.segment("thelordofmurray"))  # ['the', 'lord', 'of', 'murray']
```

Scores are log10; 40 words of unseen Scots prose score about 180 units above the same letters
shuffled (measured 19 September 2026 on the `sco` corpus, cleaner 2, five samples: 132 to 223;
`python -m cipherkit.measure_spaced_control --margin`). `moray-1568/verify.py --z` runs the
key-shuffle test (`permutation_z_key`) with this scorer and reports z = 17.0.

## What the control numbers look like

These are for `anneal`, which is still the tool for one-to-one, spaced and custom-scored ciphers; for
homophonic letters use `solve`, above. Measured 2026-09-18 on the French corpus (Montaigne,
Brantôme, Descartes), quadgram model, four seeds, 40,000 iterations each:

| Control | Token-weighted key recovery |
|---|---|
| 500 letters, monoalphabetic, 25 symbols (English test fixture) | 1.00 on every seed |
| 360 tokens, homophonic, 45 symbols, random start | 0.47 best, 0.00 worst |
| same, `frequency_init` start | 0.67 best, 0.38 worst |
| same, 5-gram, 120,000 iterations | 0.55 on every seed |
| 134 tokens, spaced, 29 symbols (27 for letters and homophones, two word-signs), Scots, eight seeds, `Segmenter.score_chunks` | 0.27 best, 0.16 median, 0.05 worst |
| same eight controls, quadgram `CharLM` over the letters with gaps dropped | 0.49 best, 0.13 median, 0.00 worst |

At eight tokens per symbol a quadgram score alone reads about half a homophonic key, and
the failure mode is the reading collapsing into e, s, n and t. Forster hit the same wall, and
word boundaries and a period lexicon (`WordLM`) carried that solve. Run the control
first so the target's number means something.

The spaced rows are the Moray 1568 shape, measured 19 September 2026 on the `sco` corpus as
cleaned by cleaner 2 (dehyphenated) by `python -m cipherkit.measure_spaced_control`, which
fixes every parameter: 134 tokens of Scots, 29 symbols of which two are word-signs for *the*
and *and*, the models built from the first 80% of the corpus (cut at a word boundary) and the
eight control plaintexts drawn from the last 20% with `matched_control(design="spaced")`,
seeds 0 to 7. The windows hold 20 to 24 distinct letters, so the homophone count moves
between three and seven. Both rows anneal the same eight draws from the same `frequency_init`
start, homophonic moves, 40,000 iterations, the kit's default temperatures, recovery
token-weighted over the letter symbols. The first row scores the gap-delimited chunks with
`Segmenter.score_chunks` (defaults; word-signs as `#`), the scorer the Moray solve used:
0.23, 0.07, 0.22, 0.17, 0.27, 0.15, 0.11, 0.05 over seeds 0 to 7. The second row scores the
decoded letters with the quadgram `CharLM`, gaps and word-signs dropped: 0.00, 0.05, 0.15,
0.11, 0.49, 0.29, 0.42, 0.05. Neither scorer reads any of the eight unconstrained. The
segmenter is the steadier of the two (every seed between 0.05 and 0.27) and the character
model the more variable (three seeds above 0.29, three at 0.05 or below, and its best decodes
are runs of e, o, t and f rather than words). The Moray folder's own four campaign controls,
run with hand-held word-signs and a duplicate-letter penalty, recovered 0.99, 0.35, 0.09 and
fragments, and the published Moray reading rests on hand-iterated fixes, not on convergence.
A spaced control is what a negative on a word-divided target has to be reported next to, and
at this length the negative is the expected outcome for both scorers.

```python
target = [...]  # the target's tokens, " " kept where the page has a gap
toks, key, pt = matched_control(corpus, target, design="spaced", n_symbols=29,
                                word_signs={"the": "[the]", "and": "[and]"}, seed=0)
```

## Temperatures

`anneal` temperatures are in the score's units. With a log10 quadgram model over a few hundred
tokens one bad swap costs 10 to 50; the defaults `t0=10, t1=0.1` read a 500-letter monoalphabetic
control on every seed tried, and `t0=2` got stuck three seeds in four. Scale `t0` with the
ciphertext length and always run several seeds.

## Transcription

What we did by hand for Ottobon f38r (hand-typed line bounds, per-line strips, a blind reader,
a token-by-token comparison, a review page) is now seven commands:

```bash
uv run python -m cipherkit.transcribe layout ottobon-1589/pages/f38r.jpg -o f38r.layout.json
#  -> 9 lines, rotate -3.25; f38r.layout.preview.png shows the bands. Edit the JSON if a band is wrong.
uv run python -m cipherkit.transcribe strips f38r.layout.json -o strips/ [--tiles 3 --scale 2.5 --pad 25 --trim]
#  -> per-line strips (or overlapping horizontal tiles), boards, manifest.json with source hash and boxes
#  (give the boards to a reader who has not seen the key; they write one line of tokens per line)
uv run python -m cipherkit.transcribe gaps strips/f38r-L03.png --min-gap 12
#  -> JSON with the blank column runs [x0, x1) between the first and last ink, to check a "|" in a transcription
#  (Moray 1568 at 35 px/mm: --dark 100 --min-ink 0.1 --min-gap 30 found all 12 gaps the transcription marks;
#  the leaf shows through, so without --dark a nearly blank line is all noise gaps; unmarked letter spaces
#  are 30-44 px and marked gaps 37-80 px, so expect extra gaps to filter by eye, and the trailing margin)
uv run python -m cipherkit.transcribe compare context.json blind.txt --names context,blind -o compare.json
#  -> 114 paired: 77 agree, 10 via alternative, 27 differ; agreement 0.76
uv run python -m cipherkit.transcribe disputed f38r.layout.json compare.json -o disputed/ --scale 3
#  -> blind boards for disagreements, unpaired tokens and lines missing from either pass
uv run python -m cipherkit.transcribe consensus context.json blind.txt -o round2.json
#  -> agreed tokens as they are, {x/y} where the readers differ: the input to the next pass
uv run python -m cipherkit.transcribe review f38r.layout.json context.json --key ottobon-1589/key.json --compare compare.json -o review.html
```

In a text pass, label every row (`L05: north`, `R14 | south`) or leave them all unlabelled.
For space-separated labels like `L05 north`, use `--space-labels` on `compare`, `consensus`
and `review` (Python: `load_pass(path, space_labels=True)`). Otherwise `L05` remains a token.
`disputed` reports an error if a disputed line falls outside the layout.

`layout --crop auto` takes the paper as the largest bright run of rows and of columns inside a dark
frame, which is what a DECODE photograph of a page needs before the deskew and line finder can work.
`--flatten` subtracts the blurred background so a page that darkens towards one side gets one ink
threshold; `--slabs 4` deskews four horizontal pieces on their own when the sheet curls in the
photograph (the Ferdinand 1635 photographs are level at the top and three degrees off at the foot),
and `strips` cuts each line with its own residual angle from `line_rotate`.

The numbers above are the real f38r run against the blind reading from September 2026; the
hand-made comparison in the research folder recorded 84 agreements and 30 disagreements on a
slightly earlier context pass, so the tool reproduces the process. The line finder deskews by
maximising the variance of the horizontal ink profile (the page is 3.25 degrees off), masks scan
borders, finds text blocks, splits each block at its own valleys, and widens each line to the
midpoint of the gap so superscript numbers stay in the strip. Alignment is Needleman-Wunsch over
tokens, so an extra or missing token does not shift every later comparison. Layout files and
manifests are the evidence record: a crop can be cited by file hash and box.

## Period corpora

`python -m cipherkit.corpora fetch all` (about 40 s, 20 MB, gitignored) builds one corpus per
language from sources chosen for period and register, not size. Documentary editions on the
Internet Archive supply the diplomatic register the targets are written in; Gutenberg supplies
clean literary prose of roughly the right century. Word counts after cleaning, 2026-09-18:

| Lang | Words | Documentary sources (IA OCR) | Literary sources (Gutenberg) | Targets it serves |
|---|---|---|---|---|
| fr | 2.31 M | Henri IV lettres missives t.1 (Xivrey), Richelieu papiers d'Etat t.1 (Avenel) | Montaigne, Brantôme, Descartes | Forster 1644, Richelieu 1629, Cocquet 1616, Boreel 1653 |
| it | 0.35 M | Dispacci veneti alla corte di Francia 1589, Albèri Relazioni s.1 v.1 | Machiavelli | Ottobon 1589 |
| de | 0.34 M | Politische Correspondenz Friedrichs des Grossen v.22 (German half) | Lessing, Schiller/Goethe letters, Goethe | Starhemberg 1758, Ferdinand 1635 |
| es | 0.84 M | CODOIN t.8 | Lazarillo, Hurtado de Mendoza, Cervantes | SP 53/22 f.52 |
| la | 0.43 M | Petrarca Epistolae, Nadal Epistolae 1546-1577 | Caesar, Descartes | Worcester 1526, Ferdinand 1635 |
| sco | 0.37 M | Diurnal of Occurrents 1513-1575, Knox Works v.1 | | Moray 1568, Davison 1584 |
| nl | 0.13 M | | Vondel, Multatuli | Vande Perre 1653 |
| en | 0.70 M | Bruce, Charles I in 1646; Evelyn correspondence v.4; Nicholas Papers v.1–2 | Doyle, Dickens | Royalist 1646, Boswell 1643, Burgess 1912 |

The cache holds the cleaned text, so every published number is tied to the version of the
cleaner that produced it: `fetch` writes `CLEANER_VERSION` (2 since 19 September 2026, when
dehyphenation was added; 1 was the line filter alone) to `corpora/<lang>/.cleaner`, and `text`
refuses a directory whose stamp is missing or older until `fetch <lang> --force` rebuilds it.

`clean_ocr` runs on every file. It first rejoins words the printer broke at the right margin, so
`pre-\nlattis` counts as `prelattis` and not as a spurious `lattis`, and a hyphen before a capital
(`Anglo-\nSaxon`) is left alone. It then drops lines that are mostly non-letters (page furniture,
tables, OCR garbage) and lines whose function words point to another language, which is how the
French half of Frederick's correspondence, the editors' apparatus in every IA edition, and
Montaigne's Latin quotations come out. The marker lists are disjoint across languages (a test
checks this); `describe` prints the marker shares so a bad file shows. Known gaps: Fraktur
editions (Arneth's Maria Theresia) OCR to nothing and are excluded; Dutch has no 17th-century
letter edition online in plain text, so Vondel carries it; Italian is Venetian diplomatic prose,
which is right for Ottobon but not for Tuscan targets.

Every source id was verified by fetching it and reading the title and marker counts. Five of
the first Gutenberg ids tried were wrong editions (a Finnish Nathan der Weise, two English
translations, two Latin texts that were mostly English commentary), so add a source only
through `fetch`, never by editing the table blind.

## Conventions this package assumes

- A negative result is reported next to a matched control the same solver does recover.
- The target's README says which corpus (language and Gutenberg ids) its model was built from.
- Every published reading is graded per group: from a key source, from known plaintext,
  uncertain, or inferred.
