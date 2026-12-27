# The transcription rule, the placing of the groups, and the checks

| file | what it holds |
|---|---|
| `consolidate.py` | the rule that made `../transcription.txt` from the three readers' transcriptions of each set of sheets; written before the transcriptions came back |
| `layout.py` | the search for where each part lost letters |
| `layout_last.tsv`, `layout_fourth.tsv`, `layout_third.tsv` | its result for each part, then the same search on five letter-shuffles of the part and under twenty random column orders, then the lines under the placing found |
| `control.py`, `control.tsv` | the same search on a complete part of the cable of 17 December 1919, cut down the way the last part is |
| `fourth.py`, `fourth.txt` | the placing of the fourth continuation in `../layout.tsv`, measured against the search's placing and against every near alternative |

## What the search does

The column order is known. What is not known is how many letters are missing before each group the station wrote down. `layout.py` goes through the groups in order and, for every possible number of letters lost so far, keeps the best placing found. A placing is scored by how much its lines look like Russian, by the four-letter statistics of Cyphersolver's `model.py`
([dbourdeau/cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/kopp1920no551/frozen/recovery); the table's SHA-256 is `652fda4e…91bcb0c`, as their `model.sha256` records; it is not copied here). Places not filled do not count for or against. Each loss assumed after the first group costs 6 units, so that a loss is put only where the lines gain more than that. Because the search keeps only one placing per state it can miss the best one, so it is run three times with different costs while searching (6, 12, 24), and the three results are judged by the one score.

    python3 solve/layout.py MODEL.bin [last|fourth|third]
    python3 solve/control.py MODEL.bin path/to/cyphersolver/targets/chicherin1919caw6241/decryption.txt

## Results

| part | letters | score of the placing found | five shuffles | twenty random orders |
|---|---|---|---|---|
| last (47999) | 755 of 999 places written, 735 letters read | 566.5 | −135.1 to −90.7 | −141.4 to −70.9 |
| fourth continuation (47945), all 143 groups | 715 of 945 | 168.5 | −178.8 to −124.5 | −178.9 to −44.1 |
| the 675-letter part (47675) | 120 of 675 | 15.8 | 8.1 to 19.9 | 15.5 to 27.2 |

The last part and the fourth continuation stand far above their controls. The 120 letters of the 675-letter part do not, and that part is not read.

For the last part the placing found is: 240 letters missing at the head (235 before the station's first box, which is a box of dots), one group missing before the 58th box, and four letters missing at the end. For the fourth continuation it is ten losses of 5 to 60 letters (`layout_fourth.tsv`). That placing is not the one in `../layout.tsv`: see the next section.

## The fourth continuation

Under the search's ten losses, words of the printed appeal could be made out in the last fifteen lines, in some columns and not in others, and the first twenty lines did not read. The placing in `../layout.tsv` was worked out from the lines and the print (`../README.md`): two groups missed near the start, sixteen in the middle, the last thirty, and two groups on the sheet that are not part of the text. All 35 lines read under it.

`fourth.py` measures it by the same table:

    python3 solve/fourth.py MODEL.bin

| placing | score of the lines | losses after the first group | score less 6 a loss |
|---|---|---|---|
| the search on all 143 groups | 222.5 | 9 | 168.5 |
| the search on the 141 groups without *nejie* and *oafok* | 312.5 | 3 | 294.5 |
| `../layout.tsv`, station 16 alone | 394.3 | 2 | 382.3 |
| `../layout.tsv` with station 9's two groups | 414.2 | | |

The search keeps one placing per state and missed this one both times. On the 141 groups it came close: the last loss exact, the middle one split in two (three groups before *vctpv*, thirteen after it), the first ten groups late.

`fourth.txt` also holds: each other group left out in place of *nejie* and of *oafok*; station 9's two groups at every other place in the middle gap, with 200 shuffles of their letters; and the three groups of the sender's correction at every place in the gaps, with 200 shuffles.

**Control.** The second part of the cable of 17 December 1919 is complete in Cyphersolver's reading (675 letters). It was enciphered again with the same column order, the first 170 letters were removed, one group further on was dropped, the last three letters were removed, and one letter in twelve was replaced at random. In four trials of five the search returned the head and the end exactly and the dropped group within three groups of its place (twice exactly), scoring 118.6 to 161.4 against −137.9 to −93.9 for the same letters shuffled. In the fifth it failed (−23.3).

## Earlier steps, not kept as files

- Before any search, 258 column orders published by Cyphersolver were tried on a first, single transcription of station 16's sheets. The order of the 17 December cable scored first on both blocks and above shuffled text, but gave no Russian, because the losses had not been placed.
- The column order was then looked for in the last part alone, with Cyphersolver's fitter (`fit.cpp` in the folder linked above) and a variant that leaves unknown places out. It found six runs of two or three neighbouring columns and no complete order. All six runs are in the order of the 17 December cable.
- The same fitter, run on a complete part of the 17 December cable with the first quarter of its letters masked, returned that cable's order.
