# Simon Dörffler to Charles XI of Sweden, Warsaw, 9 March 1685: no French queen in Poland

Riksarkivet, Stockholm, Diplomatica Polonica, SE/RA/2115/I/19/101 (R0003595), [image 277](https://sok.riksarkivet.se/bildvisning/R0003595_00277), right-hand page: the third of four pages with cipher in a despatch that begins on the right-hand page of [image 276](https://sok.riksarkivet.se/bildvisning/R0003595_00276) and ends on the left-hand page of [image 278](https://sok.riksarkivet.se/bildvisning/R0003595_00278) with the place, the date and Dörffler's signature. 31 cipher lines, 562 code groups. The images are public domain at Riksarkivet and are linked, not kept here.

The cipher is Dörffler's numeric code. Its original key survives (Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German, CC BY 4.0) and is applied here with two of its values exchanged (223 and 225), as for [the closing page of 18 June 1683](../dorffler-1683/), where the grounds are set out. Neither code occurs on this page.

## Result

Verified: 202 of 210 cipher words (96.2%). 192 read as the key gives them and 10 read only after changing one digit inside a word. Of the 8 that are not counted, 4 do not read as they stand and 4 read only if a doubtful digit is taken the second way a reader saw it. The count follows [CONVENTIONS.md](../CONVENTIONS.md) section 7: a one-digit slip counts as read only inside a word whose other groups the key reads, and a word that rests on a reader's second reading is not counted until a person has looked at the shape. The Stockholm clerk's decipherment stands between the lines of the page, so the text was not unknown: what is new here is the transcription, the count, and the places where the cipher as written departs from his.

What the figure rests on (`variants.py`):

| | words | share |
|---|---|---|
| as counted | 202 of 210 | 96.2% |
| the four second readings counted as read | 206 of 210 | 98.1% |
| the closing word, which ends on the next page, as a hole | 201 of 210 | 95.7% |
| *hete* as a hole | 201 of 210 | 95.7% |
| *hete*, *verhutten* and *euserst* as holes | 199 of 210 | 94.8% |
| the three slips the reviewers are divided on as holes | 199 of 210 | 94.8% |
| no one-digit slip counted as read | 192 of 210 | 91.4% |
| second readings read, no slip counted as read | 196 of 210 | 93.3% |
| every one of these against the page | 188 of 210 | 89.5% |

The second line is how the six earlier Dörffler folders here count. The page is over the 95% bar as counted. Two reviewing models recounted it: one has 202, the other 201, with *hete* as a hole. It is under it if the ten one-digit slips are refused, if the three slips on which the reviewing models are divided are, or if the three spellings below are.

**The slips.** Ten words read only with one digit changed, which is many for one page: *gar* (59 for 58), *Methode* (197 for 107), *verantworten* (299 for 209), *Spesen* (29 for 28), *wolte* (133 for 132), *schlecht* (41 for 42), *darauss* (33 for 32), *würde* (126 for 226), *Alliirten* (21 for 25) and *Printz* (35 for 39). In each the other groups of the word read, and the clerk's line has the word (for *schlecht* the readers could not make his word out). Mike German's transcription has the same digit as the readers at seven of the ten. At *verantworten* he has 209, the value wanted; at *Methode* he has 187 and at *Alliirten* 28, neither of which gives the word. Some of the ten may be the readers' misreadings and not Dörffler's slips. Two reviewing models read these groups from the image before opening any file. At six both see the digit the readers saw. At *Alliirten* one sees the readers' 21 and the other reads 28, as Mike German does; neither gives the word, and both are one digit from 25. They are divided at three, where a loop of the hand between the lines runs into the digit: at *verantworten* one read 209 and the other calls it open between 209 and 299; at *wolte* one read 132 and the other 133; at *Methode* one favours 107 and the other 197. If those three are the readers' misreadings, the words rest on a digit no reader set down and a model's later look at the image, and only a person's call on the shapes can make them sure; counted as holes until then, the page is 199 of 210 (94.8%).

**The page turns.** The page begins inside a word and ends inside one. Before any reading it was fixed that the groups carrying the other halves would be read by the same readers and frozen with the page (`edges.txt`), and that a split word counts as read only if both readers give the same completing groups, whole, and it then reads by the usual rule.

- The opening word. The last line of the facing page ends 192.102 (*mit le*) at the binding and this page begins 87.54 (*ge-n*). The clerk's line has *ledigen*, with empty hands; *le-gen* lacks the *di*. Both readers note that a short group hidden in the fold cannot be ruled out. A hole either way.
- The closing word. This page ends 159 (*die*) and the next begins 127.33 (*se-s*), which both readers give alike: *dieses*. It is counted as read.

**The four second readings.** *rathsamsten* (line 16: 134 and 133 first, 34 and 132 taken; the first readings give *ratohsamstin*), *gerechnet* (line 18: the three readers gave 84, 34 and 134 first; 84 gives *gerechnefo*), *bey* (line 22: 153, *biss*, first; 152 taken) and *eine* (line 29: readers A and B read 48, which gives *einh*; reader C read 18 first). Mike German has the reading taken at three of the five groups (34, 132, 152) and the first reading at two (84, 48).

**Brandenburg.** The nineteenth group of line 17 was read 361 by both readers; one reviewing model favours 261 on enlargement, the first digit having the shape of the 2 in the next group, and the other 361. The key has no value for 361 and its note makes every number from 349 up a null. 261 is *Brandenburg*, which is what the clerk wrote and what Mike German's transcription has. One digit off and a whole word by itself: a hole. No edit is made; the group stands as `_` in the decode.

**Spellings.** A word is counted as read in the writer's spelling when he uses that spelling elsewhere or print of the time has it. His other pages are counted in Mike German's rough transcription of the four volumes ([`p5_lines.jsonl`](https://github.com/dbourdeau/cyphersolver/blob/main/research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl) in Cyphersolver); print is the [Deutsches Textarchiv](https://www.deutschestextarchiv.de/), 1600 to 1720, searched on 18 December 2026.

- *frantzösche*: *frantzös-c-he* stands in five other places in his hand (once as *frantzöschen*) and *frantzös-i-s-c-he* once.
- *wol*: *wo-l* stands 42 times in his hand, by itself and in longer words such as *gleichwol*; *wo-h-l* never.
- *hete* for *hette*: once in his hand, on this page, against *he-t-te* thirteen times, six of them in *hetten* (one is on this page). Print has *hete* for *hätte* twice (a newspaper of 1609 and Calvi 1627). One reviewing model accepts it and the other would make it a hole, as a dropped *t*; the table gives the count both ways.
- *verhutten*: the single letters and syllables of the key have no umlauts. Once in his hand; print has *verhütten* 32 times.
- *euserst*: once in his hand; print has it 40 times (Fleming 1642, Spee 1647).
- *alsden*: once in his hand; print has it 28 times.

*Eine*, where readers A and B take the clerk's word for *keine* (Mike German reads it *eine*). Line 29 has 231 (*ein*) and then *e* or *h*, with no *k* before it. The sentence is German without it: *eben so wenig ... eine frantzösche Königin in Pohlen leyden könnte*.

The transcription is by AI sessions; no person has compared it with the image. The cipher on the other three pages of the despatch is not read here.

## Reading

Clear words on the page are in italics; they are loosely read and are not part of the count. [Square brackets] mark letters the numbers as read do not give, and at the end the letters that stand on the next page. The four words in bold are the holes, shown as the key gives them, with _ for the group that has no value in the key; the four underlined words rest on a reader's second reading of a digit. The spelling is lightly normalised: nouns have capitals, umlauts are added, *Inconvenientien* has v for the u of the cipher and *Jacobum* J for its i.

> ... **gen** Händen zu reussiren vermeinte. *Worauf ich replicirt,* ich wuste ga[r] wol die [Me]thode, so anderer Potentaten Ministri umb ihrer Herren Interesse zu befördern gebrauchten, allein derselben nachzufolgen *stünde mir nicht* zu, würde es auch nicht [ver]antworten *können, wann* E. K. Mt. ich der*gleichen oft*mahls vergeblichen Spese[n] und *Un*kosten verleiten wolt[e]. *Ad haec ille: es müste* doch gleichwol etwas *in* paratis sein, umb Freunde damit zu machen, *sonsten würde* ich schle[c]ht zurechte kommen. *Hierauf erzehlte er mir,* was für Anschläge auss dess Bethune Eingeben die Königin hete, umb die Legation nach Franckreich zu poussiren. Dann weil *hier in Pohlen unmöglich* wäre, so viel Fussvolck, als zur bevorstehenden Campagne von nöthen, aufzu*bringen, würde es* heissen, dass man den König von Franckreich darumb ersuchen müste. *Dieses nun undt alle* da[r]auss erfolgende Inconvenientien zu verhütten, [wür]de *am* <ins>rathsamsten</ins> sein, *dass der* Kayser mit seinen A[l]liirten, den Churfürsten zu **_** und den Hertzog in Curland dazu <ins>gerechnet</ins>, **ta** Corpo von acht biss zehen tausend Mann zu diesem Feldtzug zu Hülf geben, *und vermeynte er,* E. K. Mt. würden alsden auch ihre Auxilia, wann sie *darumb* ersucht würden, herein in Pohlen senden, welche sie *damahls schon* <ins>bey</ins> Königs Michaels Regirung *dem* damahligen Abgesandten Breza versprochen. *Weyl aber der fürnehmste Zweck* dieser Legation wäre die Mariage mit Mademoiselle **g** Bourbon, welche die Königin für den Print[z] Jacobum zu procuriren sich euserst bemühete, *so glaubt er, dass* E. K. Mt. Interesse eben so wenig als dess Kaysers seines <ins>eine</ins> frantzösche Königin in Pohlen leyden könnte, begehrte demnach zu *wissen*, ob ich Ordre hette, mich *in diesem passu mit ihm* anzuspannen und die[ses] ...

The sentence runs on over the page, where the cipher goes on *dieses Werck hin*[*tertreiben*]. Of the clear words, *stünde mir nicht*, *undt* and *er* follow reader B where reader A has *stunde nur nicht*, *endt* and *Er*. *Un* and *wissen* are neither reader's: both read *an*, and A has *reisen*, B *wißen*; *Un* is taken from the sense and is uncertain. Reader B has *glaubte* for *glaubt*, and one reviewing model reads *Ad hoc ille* for *Ad haec ille*. The rest are reader A's, with capitals changed.

The holes:
- `gen` is the end of *ledigen*, begun on the facing page (above).
- `_` is the group read 361, which has no value; 261, *Brandenburg*, is wanted (above).
- `ta` (131) stands where the clerk has *ein*, which is 231. A whole word, one digit off.
- `g` (47; a reader's second reading is 17, *d*) stands where the clerk has *de*, which is 77. Mike German has 87 (*ge*).

*Nachzufolgen*, *anzuspannen* and *zurechte* are one word each here, though the hand between the lines writes *zu folgen* and *zu rechte* apart; as two each the count is 205 of 213 (96.2%). Four cipher words are parts of words finished in clear on the page: *der*gleichen, oft*mahls*, Un*kosten* and *aufzu*bringen. Each is counted as one cipher word and each reads; without them it is 198 of 206 (96.1%).

## Translation

... thought to succeed with [empty] hands. To which I replied that I knew very well the method that other potentates' ministers use to further their masters' interest, but that it was not for me to follow it, nor could I answer for it if I were to lead Your Royal Majesty into such often fruitless expense and cost. To this he said: there must all the same be some ready money to make friends with, or I would fare badly. He then told me what designs the Queen had, at Béthune's prompting, to press ahead with the embassy to France. For since it was impossible here in Poland to raise as much infantry as the coming campaign needs, it would be said that the King of France must be asked for it. To forestall this and all the difficulties that would follow from it, the wisest course would be for the Emperor with his allies, the Elector of [Brandenburg] and the Duke in Courland counted among them, to give [a] corps of eight to ten thousand men in aid for this campaign; and he thought Your Royal Majesty would then also send into Poland, if asked, the auxiliaries that Your Majesty had already promised at that time, under King Michael's reign, to the then envoy Breza. But since the chief aim of this embassy was the marriage with Mademoiselle [de] Bourbon, which the Queen was doing her utmost to obtain for Prince Jakub, he believes that Your Royal Majesty's interest could no more suffer a French queen in Poland than the Emperor's own, and so wished to know whether I had orders to pull together with him in this matter and [to help thwart] this ...

The speaker is the Imperial minister at Warsaw: the facing page, not read here, brings him in in clear as *dem alhiesigen Käyserlichen Ministro* (Mike German's rough transcription and a reviewing model's reading of the image). "To help thwart" is on the next page. *Sich mit ihm anzuspannen* is to harness oneself beside him; it is rendered "pull together". The Queen is Marie Casimire, Béthune the French diplomat and her brother-in-law, Prince Jakub her eldest son, King Michael Michał Korybut Wiśniowiecki (1669 to 1673).

## How it was read

1. The page was chosen from Mike German's list of the coded pages of the four volumes: a right-hand page of a despatch whose date is not among the Dörffler pages Cyphersolver holds, and of which no second copy was found elsewhere in the four volumes (no run of more than seven of its groups recurs in his transcription). His rough transcription of the page and its decode for the first and last two lines were seen by the coordinating session before the freeze, and so was the page with the decipherment between its lines. The readers had neither his transcription nor the key.
2. The rules were written down before any reading, in the session's notes and not in this repository: which page is counted, how the first reading of a group is chosen, how the two words split at the page turns count, that a word resting on a second reading is not counted, and that nothing is added after the count is seen.
3. Two AI sessions each transcribed the page from the image alone, with no key and no other file: `blind/A.txt`, `blind/B.txt`. Both have 31 lines and 562 groups, and their first readings agree at 557. A third read the five lines where they differed: `blind/C.txt`.
4. The text was frozen before decoding: `transcription.txt`, SHA-256 `1d86f2225bc857f9659d92e10a47edc6b93f9462765b7ed372733f7820469922`, and `edges.txt`, SHA-256 `58faad8f2331cb43d2cbfcc2d09a6c83f4e9f0a0155719bf8bc75560ad8967b1`.
5. `key.tsv` was applied. Where a reader's other reading gave the word the sentence needs and the first reading did not, that one was taken (5 groups in 4 words, `edits.tsv`, kind `alt`). Ten groups give the word only with one digit changed against what the readers saw (kind `slip`), each inside a longer word.
6. Mike German's one-pass transcription, made by a model reading strips of the page, has 582 groups, twenty more than here: nine numbers that are not on the page and a stretch of eleven groups given twice. It agrees at 530 of the 562 here. 26 groups here carry a second reading; at 17 he has the first and at 6 a later one.
7. The readers were told to leave out the decipherment between the lines when deciding a digit, but it is on the crops they worked from and they wrote it down, so they were not blind to the German. The freeze shows only that no digit was changed afterwards.
8. Printed editions: Google Books and the archive.org full text were searched on 18 December 2026 for the names and phrases of the page ("Dörffler" with Warschau, 1685, Bethune, Legation; "Mademoiselle de Bourbon" with "Printz Jacob" and Bethune; "Dörffler" with "Mademoiselle de Bourbon"; "frantzösische Königin in Pohlen"; "Breza" with "König Michaels" and Auxilia). No edition or quotation of this despatch was found.

`uv run python dorffler-1685/verify.py` checks the hash, every edit, that the letters of `words.txt` are exactly what the key gives, the whole-word slip test, that every word resting on a second reading is marked and counted as a hole, and the counts in `counts.json`. `variants.py` checks the hash of `edges.txt` and prints the table above. Whether a word is marked as a hole is a judgement neither can check.

Not checked: the identifications of the Queen, Béthune, Prince Jakub and King Michael are from general knowledge and were not looked up in a reference work; Breza and the Mademoiselle de Bourbon of 1685 were not identified.

## Files

`transcription.txt` frozen text; `edges.txt` the frozen groups either side of the page; `blind/A.txt`, `B.txt`, `C.txt` the readers' files (A and B with their readings of the hand between the lines); `blind/consensus.py` the majority rule; `key.tsv` the key (Mike German's transcription); `key-corrections.tsv` the two exchanged values; `edits.tsv`; `words.txt`; `decryption.txt`; `counts.json`; `verify.py`; `variants.py`.

## Open

- The four words that do not read, and whether a group is hidden in the fold before *gen*.
- The five doubtful digits behind the four second readings: lines 16 (two), 18, 22 and 29. A person's call on each shape, and on 122 in line 18 and 231 in line 29 beside them, would settle whether those words count.
- Whether 361 in line 17 is 261 in the ink, and whether the slips at 197 (line 2), 299 (line 5) and 133 (line 7) are the readers' misreadings. The page's place over the bar turns on those three.
- No person has yet proofread the transcription against the image.
- The other three pages of the despatch (image 276 right, 277 left, 278 left).

Sent to Cyphersolver as [pull request #2730](https://github.com/dbourdeau/cyphersolver/pull/2730), where the page is `targets/dorffler1682/v101p277/`. It was merged on 20 December 2026. Cyphersolver counts the ten one-digit slips as holes too, and so lists the page as read in part, 192 of 210 words.
