# Gabriel de Gramont from Rome, 20 May 1530: two letters in cipher

Bibliothèque nationale de France, français 2980, nos. 21 and 22 ([Gallica btv1b9059991d](https://gallica.bnf.fr/ark:/12148/btv1b9059991d), views 31 to 33). Gramont, bishop of Tarbes, was Francis I's ambassador to Clement VII, while an imperial and papal army besieged Florence. No. 22 is to the King ("Sire") and closes in clear "Faict a Rome le xxme jour de may M D xxx", with Gramont's signature. No. 21, to the secretary Jean Breton, seigneur de Villandry, covers a separate article for the King, which Gramont kept from the Pope. No. 22 may be that article: it explains away "these letters", written "to content someone else". Nothing on the page proves it.

Satoshi Tomokiyo [lists both](https://cryptiana.web.fc2.com/code/francis.htm) as undeciphered letters that can be read with "Gramont's cipher (1530)". George Lasry recovered that cipher in 2023 and Tomokiyo tabulated part of it from a deciphered letter. No text of either letter was found in print or online. Both readings were submitted to Cyphersolver on 25 December 2026 ([#3868](https://github.com/dbourdeau/cyphersolver/pull/3868)).

## Result

| Letter | Signs | Cipher words | Read | |
|---|---:|---:|---:|---|
| [No. 21, to Villandry](letters/no21/reading.md) | 567 | 132 | 122 (92.4%) | read in part |
| [No. 22, to the King](letters/no22/reading.md) | 1,965 | 439 | 383 (87.2%) | read in part |
| **Together** | **2,532** | **571** | **505 (88.4%)** | |

Words are counted by [CONVENTIONS.md](../CONVENTIONS.md) section 7. Eleven more words are probable, five in no. 21 and six in no. 22: one AI reader doubted a sign in each, and no person has looked at it. They are marked * in the readings. Four of the five would take no. 21 to the 95% bar.

What the figures rest on (`verify.py` prints these):

| Counted as unread as well | No. 21 | No. 22 |
|---|---:|---:|
| nothing more: the count above | 122 (92.4%) | 383 (87.2%) |
| words with the sign *n* = u | 121 (91.7%) | 364 (82.9%) |
| words with any value fixed by context | 121 (91.7%) | 321 (73.1%) |
| words with any value missing from the two published tables | 111 (84.1%) | 269 (61.3%) |

*Bailler* in no. 21 is counted because a person matched its doubted sign to the shape wanted.

## What the letters say

**To Villandry.** Gramont has given the bearer an article addressed to Villandry but meant for the King; Villandry should ask for it if the bearer forgets. The Pope pressed him to write what is in the long letters of the twentieth, and Gramont showed him all of it to put him out of suspicion. If the King wishes to favour a party named by a single sign, it must be done secretly.

**To the King.** The other letters were written to content someone else, and Gramont wants the Pope to go on thinking the King will do as he likes. Any open help to the party named by that sign would lose him entirely. The Pope is so well disposed that he has declared he will go to Avignon, to recover what his predecessors lost there; Gramont does not believe it, unless the declaration of the liberty of Florence is in the King's hands. His advice is either to hold the town and the force, with a declaration of its liberty, or to give the Pope's ambassador and ministers good words and maintain the same party underhand. If the Pope learned of that through the Emperor, he might throw himself into "their arms" out of despair.

The sign (`HHW`, a long bar with two uprights) stands after *ausdictz* and *lesdits* in no. 22 and after *favoriser* in no. 21. "Florentins" fits all three places. No glossed letter has it, so it is a guess and counts as unread.

## The key

`key.tsv` has the values of Lasry's and Tomokiyo's published tables. `key-corrections.tsv` has 26 signs that the tables lack or give differently:

- **17 from glosses.** Other letters in this cipher have the recipient's clerk's decipherment between the lines or in the margin: français 3019 ([btv1b9059994n](https://gallica.bnf.fr/ark:/12148/btv1b9059994n)) and 3040 ([btv1b9059870w](https://gallica.bnf.fr/ark:/12148/btv1b9059870w)). *x* and one form of *e* (`CV`, `AR`) rest on few glosses and are probable.
- **9 from the context of no. 22**, seven letters and two nulls. A reader given the text with these signs blanked had to find the value forced in at least two different words, with no exception. (For `B2T` the reader left open i or y, which this cipher does not distinguish.) They fit every place where they occur, except one *n* cut off at the fold.

*n* = u was tested by a rule written before no. 22 was transcribed: it had to complete every word, in at least five words whose other signs were already known, and not only after q. It fits 19 of 20 places in ten different words (*aultrui, advint, vouldra, vous, veult, pouvés* and others).

Not accepted, so their words are unread:

| Sign | Probable value | Why not |
|---|---|---|
| `LAMd`, `DT`, `G8` | a, a, con | forced in one word only (*maintenir*, *la*, *contraire*) |
| `IS3`, `IS4` | b | the sense wants b (*doibs*, *semblables*, *semblast*); the nearest glossed shape is p |
| `PLB`, `ZH`, `B3S`, `SLB`, `XM`, `AST`, `CP`, `VVd` | c, f, i, ll, i, i, x, m | one place each |
| `S0`, `BL1`, `BL2`, `B2`, `B3`, `PI`, `HHW` | none | stand alone |

`FF` = o (*vous*, *sot*) is Tomokiyo's value. A search of the glosses had matched it to another, horned sign (d); the shapes differ. Without those two words no. 22 has 381.

In the letter of 21 July 1530 (français 3071 no. 7), read for [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/gramont1530), two signs between *le* and *vouloir* are left without a value. They look like the double long s (`SS2`) and the barred z (`ZB`), which are nulls here in all 90 places. That letter's image was not compared.

## The unread words

**No. 21** (five, and the probable *baillé*, *fondement*, *lui*, *tout* and *à*): the first sign, cut at the page edge; *satasfaire* for *satisfaire*, a slip of the writer; *le* and *favoriser*, each with its first sign cut; and `HHW`.

**No. 22** (fifty, and the probable *lettres*, *affaires*, *affection*, *maintenir*, *pense* and *vous*): 27 hold a sign without an accepted value; 9 are blotted, written over or cut at the fold; about 14 are the writer's slips or doubtful spellings (*iee* for *je*, *mai*, *sembera*, *minisres*, *sa* for *sait*, *et* twice where it is not wanted). Slips and lost signs together come to 23, and the bar allows 21, so better key values alone cannot bring this letter to 95%.

Lines 27 and 28 say "doibs dire que je vous doibs dire que". The repetition is the writer's.

In line 11 *quel?ue* has one sign written over another: con over q. With q it is *quelque*, with con *quelconque*.

## How it was read

1. Two AI readers (Claude) transcribed each letter from strips of the Gallica images, with a chart of sign shapes and no key. In no. 21 their first readings agree throughout. In no. 22 they differ at 37 places, 18 of them between two similar signs, a and l; a third reader, who did not see the key, settled those.
2. The transcriptions were fixed before decoding. One line of no. 22 was corrected afterwards: at line 7, signs 20 and 21, a third reader's label had been entered one place too far on, over a sign both readers agree on.
3. The key was applied without edits. `words.txt` cuts the result into words and marks the unread ones with `^`.
4. A person matched twelve enlarged signs of no. 21 to a sheet of shapes (`sign-check.tsv`). Seven of eight controls were right. One of the four doubtful signs was settled, the first of *bailler*.
5. Gemini 4 Neon reviewed both letters read-only. It read 115 signs of no. 21 before opening the transcription, and differs at one, which is cut. It read 78 signs of no. 22 without the main sign chart, and after checking the ink found no error in the transcription. It confirmed that the words follow from the key and that *n* = u is sound. On no. 22 it found that `LAMd`, `DT` and `G8` did not meet the rule for context values, which took six words out of the count, and that the count without context values had left out the two nulls. It holds that no value fixed by context should enter the main count; that count is in the table.
6. Codex declined to review no. 21 as a cipher. Asked instead to match unclear handwriting to samples, and not told that the text is a cipher, it got all seven control signs right. Of the five doubted signs it agreed on those in *baillé*, *fondement* and *tout*, and chose the other of the two shapes in *lui* and *à*. By the counting rule an AI's answer settles none of them.

**Print.** Google Books full text: 19 searches for no. 21 and 10 for no. 22, by phrases and names. Le Grand, *Histoire du divorce*, vol. 3, was scanned in OCR through 17 June 1530. Nothing was found. Molini, Charrière and the archive.org full text were not searched.

**Not checked.** The clear opening of no. 21 is not transcribed. Nobody has compared either transcription with the page as a whole.

## Files

`signs.tsv` describes the shape behind each label. `letters/no21`, `letters/no22`: `transcription*.txt`, `words.txt`, `decryption.txt` (the key applied, unedited), `counts.json`, `reading.md`. `readers/`: what each reader wrote. `verify.py` checks the transcription hashes, that every word is what the key gives, and the counts. The images are linked, not kept here.
