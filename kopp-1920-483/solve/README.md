# How the column order was found

The search is Cyphersolver's transposition fitter for the Kopp radiograms, used unchanged:
`targets/kopp1920no551/frozen/recovery/fit.cpp` and `model.py` in
[dbourdeau/cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/kopp1920no551/frozen/recovery)
(folder last changed in commit `ecbae1320`, 12 Dec 2026). It is not copied here. The Russian 4-gram table it
reads was built with their `model.py`; its SHA-256, `652fda4e…91bcb0c`, is the one their `model.sha256` records.
Built on macOS with `clang++ -O3 -std=c++17` (against the macOS 26 SDK). Each line of input is
`name low-width high-width shuffles steps restarts`; for this text `69051 15 32 0 40000 8` (the width scan) and
`69051 25 25 40 40000 8` (40 shuffles at width 25). The stream is the 500-letter body after the edits in
`../edits.tsv` that were made before decoding (the three repeats dropped, the short group padded, the
five-letter reading of group 21.1).

| file | what it holds |
|---|---|
| `width_scan.tsv` | best order and score at each width from 15 to 32 |
| `shuffles_w25.tsv` | the real text (shuffle 0) and 40 letter-shuffles of it, at width 25 |
| `consolidate.py` | the rule that made the transcription from the three blind passes |
| `pilot_width_scan.tsv` | the same width scan on the earlier single transcription, made before any key was known |
| `control_551.tsv` | the control: radiogram 551 at width 22, its text (shuffle 0) and one shuffle |

Columns of the TSVs: name, shuffle (0 = the real text), width, score, order.

Results on the transcription as it stands:

- Width 25 scores 0.628 with the order in `../key.json`. The next best width, 28, scores 0.082.
- At width 25 the best of the 40 shuffles scores 0.074.

The same search was first run on a single earlier transcription made before any key was known. It found the same order at width 25, scoring 0.749.

**Control.** Run the same way on radiogram 551 (Cyphersolver catalogue 6897), whose key Cyphersolver already holds, the search returned exactly the published 22-column order. It scored 1.214, against −0.023 for that text shuffled.
