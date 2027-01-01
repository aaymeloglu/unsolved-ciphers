# A picture postcard from Deutsch-Landsberg to an artist in Vienna, 29 July 1901

Picture postcard "Gruß aus Deutsch-Landsberg" (Kunstverlag H. Kölz, Wien-Graz, Nr. 1440), posted at Deutsch-Landsberg in Styria on 29 July 1901 and delivered in Vienna the next day, addressed to Herrn Henry B[...], Künstler, Wien II, Ausstellungsstraße 142. Under the picture, in clear: *sendet Ihnen Amalia Lang*. Up the right margin of the picture side, four lines in a sign script.

Scans: Wikimedia Commons, [picture side](https://commons.wikimedia.org/wiki/File:Deutschlandsberg_um_1895_Geheimschrift_Bildseite.jpg) and [address side](https://commons.wikimedia.org/wiki/File:Deutschlandsberg_um_1895_Geheimschrift_Anschriftseite.jpg), uploaded by Josef Moser, CC0; reduced copies here as `card-picture.jpg` and `card-address.jpg`. Cyphersolver catalogue 5506 and 7264 (the same card entered twice).

## Result

**Substantially deciphered: the whole message is understood and the key is complete, but 21 of 30 cipher words read by the counting rule, short of the 85% needed for deciphered.** The key is recovered from the ciphertext alone: the alphabet written in order, two letters to a cell, over nine cells of a grid and four wedges (a pigpen alphabet). No reading of this card was found in print or on the web.

The count follows `CONVENTIONS.md` section 7: a word counts when the key gives it from the frozen text, with no reader's second reading taken. Three more words are probable: each reads when one sign is taken in a second reading the blind readers gave, and no person has checked those shapes. The rules written down before the text was frozen (`DESIGN.md`) let such a word count; section 7 does not, and section 7 decides. `python3 verify.py` prints each step:

| | words | |
|---|---|---|
| **As the frozen transcription stands, no alternative used (the count)** | **21 of 30** | **70.0%** |
| With the three probable words, *lieb*, *schreibst* and *Geheim* | 24 of 30 | 80.0% |
| If *herzhaften* is allowed: three readers gave its t as an alternative, but the cut-out shows no dot | 25 of 30 | 83.3% |
| If the three marks that are not letters are also set aside | 27 of 30 | 90.0% |
| If *schreibe* is also allowed: the writer drew b where h belongs and struck out a false start after it | 28 of 30 | 93.3% |

The six words that do not read from the signs as drawn: *bitte nur*, *bitte* and *Kutt* each follow a mark no reader could classify; *schreibe* needs one sign exchanged and one dropped; *one* stands for *ohne* (the h is not there); *herzhaften* is written *herzhafsen*. *Kutt* is also not the word the sense wants: *Kuss* needs both of its last wedges without their dots, and both dots are clear. s and t share a cell and differ only by the dot, and in these two neighbouring words the dot is wrong on all three wedges: missing on the t of *herzhaften*, present on both s of *Kuss*.

## Reading

Line by line. `[mark]` is a sign outside the alphabet (below). Square brackets inside a word are letters the card does not give. `[?Kuss]` is the word the sense wants where the card has *Kutt*.

| | |
|---|---|
| 1 | Bitte schreibe mir nicht, wenn du mich ein bischen |
| 2 | lieb hast. Ich komme bald wieder nach Wien. Wenn du mir |
| 3 | schreibst, [mark] bitte nur Karten o[h]ne Geheim schrift [mark] bitte. |
| 4 | Mit herzhaf[t]en [mark] [?Kuss] Deine Malci |

Capitals and full stops are added. The two sentence breaks are on the card as gaps about twice the ordinary word gap (136 px after *hast*, 137 after *Wien*). The comma after *nicht* is on the card (a small tick below the line). *wenn du*, *ein bischen* and *bitte nur* are each written as one word, *Geheim schrift* as two.

## Translation

Please do not write to me, if you are a little fond of me. I am coming back to Vienna soon. If you do write to me, [mark] please only cards without secret writing, [mark] please. With a hearty [mark] [?kiss], your Malci.

Malci is a pet form of Amalia. The greeting in clear under the picture uses the formal *Ihnen*; the cipher says *du*. *Mit herzhaften* has the ending *-en* where *mit herzhaftem Kuss* is the standard form.

## The key

| cell | no dot | one dot |
|---|---|---|
| bottom and right (mirrored L) | a | b |
| left, bottom, right (U) | c | d |
| left and bottom (L) | e | f |
| top, bottom, right | g | h |
| closed square | i | j |
| top, left, bottom | k | l |
| top and right | m | n |
| top, left, right | o | p |
| top and left | q | r |
| wedge, point down | s | t |
| wedge, point at the right | u | v |
| wedge, point at the left | w | x |
| wedge, point up | y | z |

Twenty of the 26 signs occur on the card. The search on lines 1 to 3 gave values to 19 signs. Eighteen sit where the alphabet in order puts them. The nineteenth is an h drawn with two dots in *schreibst*, which occurs once and was given g. j, p, q, v, x and y do not occur. z occurs once, in line 4, and has its value from the order alone. g occurs once (*Geheim*), and only by an alternative reading: its dot stands outside the sign.

The position of the dot carries nothing. The two readers who recorded positions put the dot inside the sign (in the angle of a corner, between the arms of a wedge) on all 67 dotted signs but six: the dot at *Geheim*, which both put outside the sign to the right, and five wedge dots that one of the two put just above the arms.

## Three marks that are not letters

Three signs fit no cell: before *bitte nur* (line 3, cut-out 3.10), before the last *bitte* (line 3, cut-out 3.41) and before *Kutt* (line 4, cut-out 4.14). All five readers set the second and third apart from the alphabet; three of five did so for the first, and the other two gave a blotted wedge with the same doubt.

They are not drawn alike. The first is a wedge, point down, closed across the top by a wavy bar that curls up at the right. The second is two crossing strokes with a heavy stroke down the left side. The third is a small, heavily inked triangle, point down, with a spur at the upper left. What they share is their place: each stands after a word gap (112, 74 and 132 px; the card's median word gap is 74) and at letter distance from the first sign of the next word (20, 9 and 34 px; the median inside a word is 31), and no letter put there makes German of *bitte*, *bitte* or *Kutt*. The alphabet is complete without them.

What they are is not known. They may be signs the writer struck out, as she struck one out in *schreibe*; a heart, a cross for a kiss or a mark of emphasis would also fit where they stand.

## How it was read

1. **Check that it is open.** No target, pull request, issue or branch at Cyphersolver on 11 Dec 2026 (whole-repository search for the place name, the catalogue numbers and the publisher). Not in Klaus Schmeh's postcard posts as far as a web search shows, not in the two papers on enciphered postcards that the search returned (Aanje 2025, HistoCrypt). The Commons pages have no talk page and the image is used on no wiki.
2. **Rules first.** `DESIGN.md` was written before any reader had reported: line 4 held out, how words are counted, what a hole is. One section was added after the first reader's file arrived and before the text was frozen; it says so and why.
3. **Five blind readers.** Three read the margin as running text from five overlapping enlargements (`pack/`). Two read 160 numbered cut-outs (`crops/`), made from ink blobs and not from any reading, and recorded where each dot sits. None was told a language or anything about the content. Their files are in `readers/`.
4. **Freeze.** `solve/consolidate.py` applied the rules: the reading most readers give is the text, every other reading is kept as an alternative. 159 signs in 30 words; 119 signs unanimous, 40 with an alternative. Hashes in `FROZEN.sha256`, recorded before any value was assigned.
5. **Controls before the search.** `solve/control.py`: four German postcard messages that are in no corpus file, cut to 21 words, enciphered with a random key. The search read 84 of 84 words with umlauts written out, 84 of 84 with bare vowels, 82 of 84 with umlauts as single signs, and with 4% of the signs replaced at random every word but those hit (75 of 84). At 25 words, the length of lines 1 to 3, it read 100 of 100, and at 30 words 120 of 120.
6. **Search on lines 1 to 3 only.** Simulated annealing over a letter 4-gram and word model of German (`solve/solver.py`, corpus list in `solve/corpus.txt`). Four of 24 restarts reached the same best score. Eighteen of the 19 signs it valued are in alphabet order over the cells (the other is the two-dot h).
7. **Line 4 with that key.** As frozen, three of its five words read (*mit*, *deine*, *malci*). *herzhafsen* is *herzhaften* with one dot missing, and its z has its value from the alphabet order, not from the search. *Kutt* does not read. The test set in `DESIGN.md` (all words of line 4 but one) is not met by the signs as drawn; it is met only if *herzhaften* is allowed. The key does not rest on line 4: it is the alphabet in order.
8. **Permutation control.** The key's letters shuffled among its signs 2,000 times (`solve/zscore.py`): the key scores 18 standard deviations above the shuffles, and no shuffle reaches it.
9. **Search for the plaintext.** No hit for the sentences or for the names on the web.
10. **Independent review.** Gemini (gemini-4-neon-high, read-only, given this folder and the counting rule) checked all 30 words against the cut-outs. It agreed with the key and the reading, and with 21 of 30 for the text as frozen. It judged the dot wanted at 4.11 not to be on the card; the cut-out bears that out, and *herzhaften* is not counted. The description of the three marks, the gaps around them and the remark on the dots of *herzhaften* and *Kuss* follow its observations, each checked on the cut-outs or the measured boxes.

## Words that needed a decision

| word | on the card | what was done |
|---|---|---|
| *schreibe* (line 1) | s, c, then a b with a second sign hung on its upright, crossed by ticks, then r, e, i, b, e | The writer drew b (two sides) where h (three sides) belongs and struck out a false start. Not counted. |
| *lieb* (line 2) | the first sign has a blot at the top of its upright | f as frozen (three readers), l as the alternative (two readers gave it first). |
| *schreibst* (line 3) | the h has two dots | Frozen with two dots; one dot is the alternative three readers gave. |
| *bitte nur* (line 3) | the first t has its dot run into the arm | s as frozen, t as the alternative four readers gave. |
| *ohne* (line 3) | o, n, e | Not counted. |
| *Geheim* (line 3) | the first sign's dot stands outside it, to the right | h as frozen, g as the alternative four readers gave. |
| *herzhaften* (line 4) | the wedge for t has a knob on the end of its left arm, like the undotted s of *schreibst*, and no separate dot | s as frozen. Three readers gave t as an alternative, the two who read cut-outs did not. Not counted. |
| *Kutt* (line 4) | a mark, then k, u, and two wedges each with a clear dot | Not counted. *Kuss* needs both dots gone. |

## Files

| | |
|---|---|
| `DESIGN.md` | Rules, written before the freeze |
| `card-picture.jpg`, `card-address.jpg` | Both faces of the card, reduced from the Commons scans |
| `margin.png` | The right margin of the picture side at full resolution, turned a quarter-turn clockwise |
| `pack/`, `crops/` | What the blind readers were given, with their briefs |
| `readers/` | The five readers' files, as returned |
| `transcription.tsv`, `transcription.txt` | The frozen text: one row per sign with every reader's reading, and as running text |
| `FROZEN.sha256` | Hashes of the readers' files and the frozen text |
| `key.tsv`, `words.tsv`, `edits.tsv` | The key, the reading word by word, and every departure from the frozen text |
| `verify.py` | Checks all of the above against each other and prints the count |
| `solve/` | Segmentation, consolidation, the search, the controls; `solve/logs/` has their output. The corpus is not committed: `solve/fetch_corpus.sh` downloads it |

`DESIGN.md` is as it was written, in the working folder: its `blind/A` to `blind/E` are `readers/` here, and its `work/` is `solve/`.

## Open

- The three marks.
- Whether *Kutt* is a slip for *Kuss* or a word of the writer's own.
- The addressee's surname, and whether an Amalia Lang and an artist Henry B. at Ausstellungsstraße 142 can be found in the Vienna address book for 1901.
- No person has compared the transcription with the image. Two signs the reviewer found borderline and that do not change a word: 2.10 (c of *Ich*, with a blot at its upper left) and 4.08 (h of *herzhaften*).
