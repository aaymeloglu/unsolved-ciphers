# Simon Dörffler to Charles XI of Sweden, Warsaw, 22 July 1689

Riksarkivet, Stockholm, Diplomatica Polonica, SE/RA/2115/I/19/102 (R0003596), [image 540](https://sok.riksarkivet.se/bildvisning/R0003596_00540) right-hand page and [image 541](https://sok.riksarkivet.se/bildvisning/R0003596_00541) left-hand page: all the cipher of this despatch, 25 lines, 340 code groups. Cyphersolver catalogue 1773. The images are public domain at Riksarkivet and are linked, not kept here.

The cipher is Dörffler's numeric code. Its original key survives (Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German, CC BY 4.0) and is applied here unchanged, as for [the page of 6 December 1682](../dorffler-1682/).

## Result

Read in part: 113 of 120 cipher words (94.2%), under the 95% bar. 103 read as the key gives them, 10 read only after changing one digit against the ink, 7 do not read as they stand.

| | words | share |
|---|---|---|
| read, counting the ten one-digit slips as read | 113 of 120 | 94.2% |
| read with no digit changed | 103 of 120 | 85.8% |

The sense is continuous, and the Stockholm clerk's decipherment between the lines has the word wanted at six of the seven holes. The seven holes are the writer's errors, not gaps in the transcription: two blind readers agreed on 332 of the 340 groups. The transcription is by AI sessions; no person has compared it with the images.

## Reading

Clear words on the page are in italics; those are loosely read and not part of the count. [Square brackets] mark letters the cipher as written does not give. The seven words in bold are the holes, shown as the key gives them.

> *... allergnädigst erinnern daß* ich in dehnen Sachen, die dess Churfürsten zu Brandenburg Interesse bey diesem Hofe concerniren, fortan behutsam gehen, *und mit dehm, daß* ich vor diesem auf E. K. Mt. Ordre zu dessen Faveur ge[s]prochen, biss auf ferneren Bescheid an mich halten soll, *werde ich mit schul[digster ... zu menagiren mir angelegen seyn lassen; gestalten ich] auch ohne dehm* hievon weiter zu s[p]rechen für unnöthig erachtet, *nach dehm ich vernommen,* wessen sich die hiesige Proceres, **ri** auch der [König] **zwischenst** i[n] puncto securitatis dess Hertzogthumbs Preussen gegen die beyde[n] **letxrn** Reichstage allhier erschienene Churfürstliche Ministros erkläret haben.
>
> *Es hatt auch schon für 6. Wochen* der Kayserliche **Minirte** an E. K. Mt. Hofe, Graf von Nostiz, gegen dem Baron Zi[e]rowski etwas gedacht, dass die Churfürst[liche] Brandenburg[ische] Conduite in der **q**schen Sache E. K. Mt. verdächtig [vor]gekommen. *Wornach ich auch sofort meine mesures genommen. Gott aber sey Lob und Danck gesagt daß* diese Diffidenz und zu besorgende Weit[r]ung entlich einmah[l] durch die zu Altona g[lü]cklich vollzogene **tgctaten** ist **gehodan** worden. *Womit in tiefster devotion verbleibe ...*

What the holes should be, from the clerk's line, except *selbst*, which the readers could not make out there and which rests on the key (203): *wie* (`ri`), *selbst* (`zwischenst`), *letzten* (`letxrn`), *Minister* (`minirte`), *Holsteinschen* (`q`schen), *Tractaten* (`tgctaten`), *gehoben* (`gehodan`). None is one digit from the ink:

- `zwischenst`: 230 (*zwischen*) stands where 203 (*selb*) is wanted, two digits exchanged.
- `gehodan`: 76 (*da*) for 67 (*be*), two digits exchanged.
- `tgctaten`: 21 (*g*) for 121 (*ra*), a digit dropped.
- `letxrn`: 37 (*x*) for 39 (*z*) and 32 (*r*) for 132 (*te*), two errors in one word.
- `ri`: 123 for 225 (*wie*).
- `minirte`: 58 (*r*) where *s* is wanted, and the final *r* is missing.
- `q`: the group is 31 followed by part of an upright stroke at the binding fold. 314 is *Holstein*; the last digit cannot be read.

## Translation

... [Your Majesty's rescript] most graciously reminds me that I should henceforth go carefully in the matters that concern the Elector of Brandenburg's interest at this court, and that I should hold back what I have said before now in his favour on Your Royal Majesty's order, until further instruction. I shall make it my care to manage this most dutifully; as it is, I had already thought it unnecessary to say more of it, after I learned what the lords here, as also the King himself, declared on the point of the security of the Duchy of Prussia to the Elector's ministers who appeared at the two last diets here.

Six weeks ago the Imperial minister at Your Royal Majesty's court, Count Nostitz, also let fall to Baron Zierowsky that the Elector of Brandenburg's conduct in the Holstein affair had seemed suspect to Your Royal Majesty. I took my measures at once accordingly. God be praised and thanked that this distrust, and the trouble that was to be feared from it, has at last been lifted by the treaty happily concluded at Altona. With which I remain in deepest devotion ...

The men and the treaty: Johann Christoph Zierowsky, Imperial resident in Poland; Count Nostitz, Imperial envoy at Stockholm; the Altona settlement of June 1689 restored the Duke of Holstein-Gottorp. These identifications are mine, from the offices named in the text.

## How it was read

1. The despatch was chosen from Mike German's list of the 136 coded pages of the four volumes because all its cipher is on two pages and the hand is clean. Nothing was decoded before the freeze.
2. Two AI sessions each transcribed both pages from the images alone, with no key and no other file. They agreed on 332 of 340 groups. A third read the six lines where they differed.
3. The rule was fixed before decoding: the first reading of a group is the one most readers gave first (reader A's where no two agree), and every other reading any reader gave is kept after a slash. That text was frozen: `transcription.txt`, SHA-256 `e6ab1b1bd24dac5d831785804a7f785457f49544a27dfa428774b7b464b70bbe`.
4. `key.tsv` was applied. Where a reader's other reading gave the word the sentence needs and the first reading did not, that one was taken (8 places, `edits.tsv`, kind `alt`).
5. Ten groups give the word only with one digit changed against what the readers saw (kind `slip`). The clerk's line has the expected word at nine of them; the tenth, 56 for 58 in *Weitrung*, is the least sure, and the readers took the clerk's word there for *Zerrüttung* or *Weiterung*.

`python3 dorffler-1689/verify.py` checks the hash, every edit, that `words.txt` is exactly what the key gives, that every slip edit has its marked word, and the counts in `counts.json`.

## Files

`transcription.txt` frozen text; `blind/A.txt`, `B.txt`, `C.txt` the readers' files, with their readings of the clerk's line; `blind/consensus.py` the majority rule; `key.tsv` the key (Mike German's transcription); `edits.tsv`; `words.txt`; `decryption.txt`; `counts.json`; `verify.py`.

## Open

- The seven holes.
- No person has checked the transcription against the images.
- A printed edition of the despatch was not searched for.
