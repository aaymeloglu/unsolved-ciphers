# Simon Dörffler to Charles XI of Sweden, Warsaw, 22 July 1689

Riksarkivet, Stockholm, Diplomatica Polonica, SE/RA/2115/I/19/102 (R0003596), [image 540](https://sok.riksarkivet.se/bildvisning/R0003596_00540) right-hand page and [image 541](https://sok.riksarkivet.se/bildvisning/R0003596_00541) left-hand page: all the cipher of this despatch, 25 lines, 340 code groups. Cyphersolver catalogue 1773. The images are public domain at Riksarkivet and are linked, not kept here.

The cipher is Dörffler's numeric code. Its original key survives (Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German, CC BY 4.0) and is applied here with two of its values exchanged (223 and 225, see below), as for [the page of 6 December 1682](../dorffler-1682/).

## Result

Verified in part: 113 of 121 cipher words (93.4%), under the 95% bar. 105 read as the key gives them, 8 read only after changing one digit inside a word, 8 do not read as they stand. Cyphersolver's rule is followed: a one-digit slip counts as read only inside a word whose other groups the key reads; a group that is a whole word does not. Two of the eight holes are such whole-word groups: 123 for 223 (*wie*) and 117 for 317 (*König*). E. K. Mt. is one code group and counts as three words, as in the other Dörffler readings. The Stockholm clerk's decipherment stands between the lines of the page, so the text was not unknown: what is new here is the transcription, the count, and the places where the cipher as written departs from his.

| | words | share |
|---|---|---|
| read, counting the eight one-digit slips inside a word as read | 113 of 121 | 93.4% |
| read with no digit changed | 105 of 121 | 86.8% |
| if the two whole-word groups were also counted | 115 of 121 | 95.0% |
| and the last digit of *Holstein*, half hidden in the binding fold, taken as 4 | 116 of 121 | 95.9% |

**223 and 225.** Mike German's transcription of the key has 223 *wir* and 225 *wie*. The word list around them is alphabetical (222 *wer*, 224 *will*, 226 *wür*), which puts *wie* at 223 and *wir* at 225, and Dörffler uses them that way. In Mike German's rough transcription of the four volumes, 223 with 156 (*der*) stands under the clerk's *wieder* or *wider* about 30 times and 223 alone under *wie* nine times (*wie auch*, *wiewol*, *wie die Sache*); 225 with 17 (*d*) stands under *wird* seven times, 192.225 under *damit Wir*, and 151.225.16.97 under *auswircken*. No 223 stands under *wir* and no 225 under *wie*; the glosses there are rough and some lines have none. The two values are exchanged in `key-corrections.tsv`; `key.tsv` itself is German's file, untouched. Neither of us holds an image of the key, so the exchange is an inference from order and use. Neither code occurs on these pages as written; the word *wie* is written 123, one digit from 223.

The sense is continuous, and the Stockholm clerk's decipherment between the lines has the word wanted at seven of the eight holes. Five of the holes are garbled in the cipher itself, two are whole-word groups one digit off, and one, *Holstein*, is a digit in the binding fold. Mike German's one-pass transcription of the same pages agrees with this one on 330 of 340 groups; it has 123 and 117 at the two whole-word groups, as here, and 311 at the fold. Two blind readers agreed on 332 of the 340 groups. The transcription is by AI sessions; no person has compared it with the images.

## Reading

Clear words on the page are in italics; those are loosely read and not part of the count. [Square brackets] mark letters the cipher as written does not give. The eight words in bold are the holes, shown as the key gives them.

> *... allergnädigst erinnern daß* ich in dehnen Sachen, die dess Churfürsten zu Brandenburg Interesse bey diesem Hofe concerniren, fortan behutsam gehen, *und mit dehm, waß* ich vor diesem auf E. K. Mt. Ordre zu dess[s]en Faveur ge[s]prochen, biss auf ferneren Bescheid an mich halten soll, *werde ich mit schuldigster Treue zu menagiren mir angelegen seyn lassen; gestalten ich auch ohne dehm* hievon weiter zu s[p]rechen für unnöthig erachtet, *nach dehm ich vernommen,* wessen sich die hiesige Proceres, **ri** auch der **pe** **zwischenst** i[n] puncto securitatis dess Hertzogthumbs Preussen gegen die bey dem **letxrn** Reichstage allhier erschienene Churfürstliche Ministros erkläret haben.
>
> *Es hatt auch schon für 6. Wochen* der Kayserliche **Minirte** an E. K. Mt. Hofe, Graf von Nostiz, gegen dem Baron Zi[e]rowski etwas gedacht, dass die Churfürst[liche] Brandenburg[ische] Conduite in der **q**schen Sache E. K. Mt. verdächtig [vor]gekommen. *Wornach ich auch sofort meine mesures genommen. Gott aber sey Lob und Danck gesagt daß* diese Diffidenz und zu besorgende Weit[r]ung entlich einmah[l] durch die zu Altona g[lü]cklich vollzogene **tgctaten** ist **gehodan** worden. *Womit in tiefster devotion verbleibe ...*

What the holes should be, from the clerk's line, except *selbst*, which the clerk left out and which rests on the key (203) alone: *wie* (`ri`), *König* (`pe`), *selbst* (`zwischenst`), *letzten* (`letxrn`), *Minister* (`minirte`), *Holsteinschen* (`q`schen), *Tractaten* (`tgctaten`), *gehoben* (`gehodan`). None is one digit from the ink:

- `zwischenst`: 230 (*zwischen*) stands where 203 (*selb*) is wanted, two digits exchanged.
- `gehodan`: 76 (*da*) for 67 (*be*), two digits exchanged.
- `tgctaten`: 21 (*g*) for 121 (*ra*), a digit dropped; the slip rule here takes only a changed digit, not an added one.
- `letxrn`: 37 (*x*) for 39 (*z*) and 32 (*r*) for 132 (*te*), two errors in one word.
- `minirte`: 58 (*r*) where *s* is wanted, and the final *r* is missing.
- `q`: the group is 31 followed by part of a stroke at the binding fold, and 31 alone gives *q*. 314 is *Holstein*. All three readers saw the stroke and none named the digit; an independent reviewer (Codex) read it as a probable 4.

## Translation

... [Your Majesty's rescript] most graciously reminds me that I should henceforth go carefully in the matters that concern the Elector of Brandenburg's interest at this court, and that, having spoken before now in his favour on Your Royal Majesty's order, I should hold back until further instruction. I shall make it my care to manage this with the most dutiful loyalty; as it is, I had already thought it unnecessary to say more of it, after I learned what the lords here, as also the King himself (?), declared on the point of the security of the Duchy of Prussia to the Elector's ministers who appeared at the last diet here.

Six weeks ago the Imperial minister at Your Royal Majesty's court, Count Nostitz, also let fall to Baron Zierowsky that the Elector of Brandenburg's conduct in the Holstein affair had seemed suspect to Your Royal Majesty. I took my measures at once accordingly. God be praised and thanked that this distrust, and the trouble that was to be feared from it, has at last been lifted by the treaty happily concluded at Altona. With which I remain in deepest devotion ...

The men and the treaty: Johann Christoph Zierowsky, Imperial resident in Poland; Anton Johann von Nostitz, Imperial ambassador at Stockholm from the end of 1685 ([his instruction](https://projekty.upce.cz/sites/default/files/public/jahe3135/03-nostica_132428.pdf)); the Altona settlement of 1689 restored the Duke of Holstein-Gottorp.

## How it was read

1. The despatch was chosen from Mike German's list of the 136 coded pages of the four volumes because all its cipher is on two pages and the hand is clean. Nothing was decoded before the freeze.
2. Two AI sessions each transcribed both pages from the images alone, with no key and no other file. They agreed on 332 of 340 groups. A third read the six lines where they differed.
3. The rule was fixed before decoding: the first reading of a group is the one most readers gave first (reader A's where no two agree), and every other reading any reader gave is kept after a slash. That text was frozen: `transcription.txt`, SHA-256 `e6ab1b1bd24dac5d831785804a7f785457f49544a27dfa428774b7b464b70bbe`.
4. `key.tsv` was applied, with the two values of `key-corrections.tsv` exchanged. Where a reader's other reading gave the word the sentence needs and the first reading did not, that one was taken (8 places, `edits.tsv`, kind `alt`).
5. Eight groups give the word only with one digit changed against what the readers saw (kind `slip`). The clerk's line has the expected word at each, by the reviewers' reading of it; the readers' own records of the clerk's line are rougher (`blind/`). The least sure is 56 for 58 in *Weitrung*.
6. Two independent reviews (Codex, and Gemini 4 Neon through Antigravity) read the files against the images. One found that a slip I had made, *beyden* for the key's *bey dem*, was wrong: the cipher as written is right (*die bey dem letzten Reichstage allhier erschienene Ministros*). The clear words in the reading above are the editor's; `transcription.txt` keeps reader A's.

`uv run python dorffler-1689/verify.py` checks the hash, every edit, that `words.txt` is exactly what the key gives, that the number of words marked as slips equals the number of slip edits, and the counts in `counts.json`.

Not checked: Zierowsky as Imperial resident and the Altona settlement of 1689 are from general knowledge and were not looked up; Nostitz is from the linked instruction. Two web searches were made for a printed edition of the despatch; printed sources were not searched.

## Files

`transcription.txt` frozen text; `blind/A.txt`, `B.txt`, `C.txt` the readers' files, with their readings of the clerk's line; `blind/consensus.py` the majority rule; `key.tsv` the key (Mike German's transcription); `key-corrections.tsv` the two exchanged values; `edits.tsv`; `words.txt`; `decryption.txt`; `counts.json`; `verify.py`.

## Open

- The eight words that do not read, and the digit of *Holstein* in the binding fold.
- Whether the key sheet itself has 223 as *wie* and 225 as *wir*. Only a transcription of it was used.
- Nobody has yet proofread the transcription against the images.
- A brief web search found no printed edition of the despatch.
