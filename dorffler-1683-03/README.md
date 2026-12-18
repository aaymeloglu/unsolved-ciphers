# Simon Dörffler to Charles XI of Sweden, Warsaw, 5 March 1683: the burned cipher

Riksarkivet, Stockholm, Diplomatica Polonica, SE/RA/2115/I/19/100 (R0003594), [image 326](https://sok.riksarkivet.se/bildvisning/R0003594_00326), right-hand page: the second of three pages with cipher in a despatch that opens in clear on the right-hand page of [image 325](https://sok.riksarkivet.se/bildvisning/R0003594_00325) and ends on the right-hand page of [image 327](https://sok.riksarkivet.se/bildvisning/R0003594_00327) with the place, the date and Dörffler's signature. 27 cipher lines, 616 code groups. Cyphersolver catalogue 1772. The images are public domain at Riksarkivet and are linked, not kept here.

The cipher is Dörffler's numeric code. Its original key survives (Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German, CC BY 4.0) and is applied here with two of its values exchanged (223 and 225), as for [the closing page of 18 June 1683](../dorffler-1683/), where the grounds are set out.

## Result

Verified: 197 of 202 cipher words (97.5%). 193 read as the key gives them, 4 read only after changing one digit inside a word, 5 do not read as they stand. The count follows Cyphersolver's rule ([CONVENTIONS.md](../CONVENTIONS.md) section 7): a one-digit slip counts as read only inside a word whose other groups the key reads. The Stockholm clerk's decipherment stands between the lines of the page, so the text was not unknown: what is new here is the transcription, the count, and the places where the cipher as written departs from his.

What the figure rests on (`variants.py`):

| | words | share |
|---|---|---|
| as counted | 197 of 202 | 97.5% |
| no one-digit slip counted as read | 193 of 202 | 95.5% |
| the closing word, which ends on the next page, as a hole | 196 of 202 | 97.0% |
| *weil*, a reader's second reading, as a hole | 196 of 202 | 97.0% |
| *desssen* and *Ambassadur* as holes | 195 of 202 | 96.5% |
| *Afaire* and *Schazmeister* (twice) as holes | 194 of 202 | 96.0% |
| all five of those spellings as holes | 192 of 202 | 95.0% |
| those five as holes and no slip counted as read | 188 of 202 | 93.1% |
| with the key file as it stands (223 *wir*) | 195 of 202 | 96.5% |
| all of these together | 185 of 202 | 91.6% |

The page is over the 95% bar with any one of these taken away. It is under it if the writer's spellings and the one-digit slips are both refused.

**The page turns.** The page begins inside a word and ends inside one. Before any reading it was fixed that the groups carrying the other halves would be read by the same readers and frozen with the page (`edges.txt`), and that a split word counts as read only if both readers give the same completing groups and it then reads by the usual rule.

- The opening word. The last line of the facing page ends 159.16.93.20.122.211 (*die Chifre von*) and one more group that runs into the binding: a 9 stands at the crease and nothing after it can be seen. This page begins 35.127 (*u-se*). *Hause* wants 91 (*ha*). A word resting on a digit hidden in the fold is a hole.
- The closing word. This page ends 14.41.181.35.19.82 (*a-b-kan-u-f-fe*) and the next begins 28.140.32.77 (*n-wu-r-de*), which both readers give alike. With 101 (*la*) for 181 it is *ablauffen würde*. It is counted as read with a one-digit slip. The word needs both the slip and the *n* from the next page, and `verify.py`, which sees this page only, cannot check the second.

**Weil.** The sixth group of line 19 is crossed by the descenders of the word written above it. Readers A and B both read 229 (*zwar*) first, and B allowed 220 (*weil*). Mike German's transcription has 259 (*Berlin*). The reviewer, reading the line before opening any file, put 220 first and takes the tail of the last digit for a descender from the line above. The sentence wants *weil*, and the hand between the lines has it. It is a whole word by itself, so if the ink is 229 it is a hole.

**Vierzehen.** The nineteenth group of line 8 was read 735 first by both readers, with 235 (*vier*) as their second reading. Mike German has 235. The key file notes every number from 349 up as a null, so with 735 the line reads *nur zehen Tage alt*, ten days, which is German too. The count is the same either way. Fourteen days rests on the second reading, on the hand between the lines, which has *vierzehen*, and on Mike German's 235.

**Spellings.** A word is counted as read in the writer's spelling when he uses that spelling elsewhere or print of the time has it. A form that is neither is a hole. His other pages are counted in Mike German's rough transcription of the four volumes ([`p5_lines.jsonl`](https://github.com/dbourdeau/cyphersolver/blob/main/research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl) in Cyphersolver).

- *Chifre* (twice): *c-hi-f-re* stands three times there and *Chiffre* never.
- *Schazmeister* (twice): three times there, twice on this page, against *Schatzmeister* five times. German print has *Schazmeister* often.
- *Afaire*: once in his hand. German print has it ("in dieſer Afaire", archive.org `11064058bsb`; "dieſe Afaire", `11123080bsb`).
- *desssen* with three s: his habit; the despatch of 22 July 1689 has it too, and it was counted as read there.
- *Ambassadur*: *ambassad-u-r* stands five times in the rough transcription and *ambassad-e-u-r* never, though the key has 168 for *eur* and he writes *Ambassadeur* in clear on this page.
- *Partisant*: once in his hand, and no German use of the time was found (one French one, "Le fameux Partisant Davia", in Leibniz's *Sämtliche Schriften*, archive.org `samtlicheschrift0021leib`). A hole.
- *gechrieben* for *geschrieben* is not a spelling of his or of the time: a hole.

The reviewer would go further and count *desssen* and *Ambassadur* as holes too, which gives 195 of 202 (96.5%).

**Daneben.** The middle digit of the fourth group of line 4 is filled with ink. Both readers, Mike German and the reviewer take its round shape, with no dot above it, for 0, which makes 102 (*le*) where *daneben* wants 112. It is counted as a one-digit slip. If the digit is held to be unreadable the word is a hole, and the second line of the table covers that.

**223.** The exchange of 223 and 225 was found on the page of 18 June 1683 and checked there against every use of the two codes in the four volumes. Here 223 is *wie* twice; 225 does not occur.

The transcription is by AI sessions; no person has compared it with the image. The cipher on the facing page and on the next page of the despatch is not read here.

## Reading

Clear words on the page are in italics; they are loosely read and are not part of the count. [Square brackets] mark letters the cipher as written does not give. The five words in bold are the holes, shown as the key gives them. The spelling is lightly normalised: nouns have capitals, umlauts are added, and *Clavem* and *Visite* have v for the u of the cipher.

> ... **use** holen, kahm aber nicht wieder *und hat sich von der* Zeit an kranck gemacht. Die Schatzmeisterin ist darauf zu dem Gros Cantzler gefahren und, nachdem sie demselben ihr Leyd geklagt, da[n]eben zu verstehen gegeben, als ob sie schon vor drey Wochen die begehrte Chifre *nebst andern* Papieren unversehens ins Feuer geworffen und verbrandt hette. *Alß man* ihr aber gesagt, wie dass möglich were, dass solches schon vor drey Wochen geschehen, da doch der Brief nur vierzehen Tage alt were, hat sie hierauf nichts zu repliciren gewust. *Es sagte mir der Kayserl. Ambassadeur, wie ich gestern bey Ihm gewesen,* es müsse der König den Clavem zu gedachtem Briefe haben, *weil Er* den Cron Schatzmeister darauf so ernstlich zur Rede setzen dür[f]fen. *Und sagen die jenigen, welche mehr alß andere zu wißen vermeinen, alß wan* der Cron Schazmeister **gechrieben**, der König were dergestalt übel disponirt und an den Füssen geschwollen, *daß Er schwerlich* über zwey Jahr leben würde, sollte also Franckreich bey Zeiten an einen, der von ihm dependiren würde, gedencken. *Dehm sey nun wie ihm wolle, einmahl ist gewiß, daß Ihm* der Cron Schatzmeister nichts Gutes bewust sey[n] mus, weil er die Chifre herzugeben sich geweigert, über desssen Conduite in dieser Afaire sich iederman verwundert, *nachdehm Er jeder Zeit* vor einen der klügsten Köpffe allhier gehalten worden. Die Brandenburger, **rar** grosser Freund und **partisant** er ieder Zeit gewesen, allarmiren sich nicht wenig über diesen Zufall. *Undt hat neulich der* Brandenburgsche Ambassadur von Krokau seine Passion so wenig bergen können, *daß Er von dem Kayserl. Gesandten* in der Visite zu wissen begehret, wie es *dahmit dehm* **tausend** Schazmeister ab[la]uffe ...

The sentence runs on over the page, where the first cipher groups are *n würde*: *ablauffen würde*. Of the clear words, *schwerlich* is reader B's reading (reader A has *ehrlich*), and *Es sagte* and *dahmit* are taken from the image after the reviewer questioned the readers' *Er sagte* and *Dieweil* or *Damit*; the reviewer reads the second *Doch mit*. The rest are reader A's.

The holes:
- `use` is the end of *Hause*, whose first group is cut by the fold of the facing page (above).
- `gechrieben` (87.16.22.123.18.67.28) is *geschrieben* without its s. The hand between the lines has *geschrieben*.
- `rar` (121.32) stands where the hand between the lines has *gar*, with *derer* added above the line before it. The relative pronoun the sentence wants is not in the cipher. Reader B and the third reader allow 124 for the first group (*ror*); Mike German has 131 (*tar*). None gives a word.
- `partisant` is *Partisan* with a t too many (above).
- `tausend` is 248 where the other three places on the page that name the Crown Treasurer have 284 (*Cron*): two digits changed places. It is a whole word and two digits off.

The four slips, each one digit off inside a word: *daneben* (102 for 112), *dürffen* (18 for 19), *seyn* (29 for 28) and *ablauffen* (181 for 101). At all four Mike German's transcription has the same digit as the readers here.

The words are divided as the hand between the lines divides them. *Herzugeben* is one word here and *ieder Zeit* two; the other way about, the count is the same to a tenth of a percent.

## Translation

... fetch [it from home], but did not come back, and from that time on has given himself out as ill. The Treasurer's wife thereupon drove to the Grand Chancellor and, after pouring out her distress to him, made out besides that she had already, three weeks ago, by mischance thrown the cipher that was asked for into the fire with other papers and burned it. But when she was told, how could it be that this had happened three weeks ago already, when the letter was only fourteen days old, she had nothing to reply to this. The Imperial ambassador told me, when I was with him yesterday, that the King must have the key to the said letter, since he had ventured to call the Crown Treasurer to account over it so sharply. And those who think they know more than others say that the Crown Treasurer is supposed to have [written] that the King was in such poor health, and so swollen in the feet, that he would hardly live more than two years, and that France should therefore think in good time of someone who would depend on it. Be that as it may, this much is certain, that the Crown Treasurer must have a bad conscience, since he refused to hand over the cipher. Everyone wonders at his conduct in this affair, he having always been held one of the cleverest heads here. The Brandenburgers, [whose very] great friend and [partisan] he has always been, are not a little alarmed at this incident. And the Brandenburg ambassador von Krokau was lately so little able to hide his partiality that at the visit he asked the Imperial envoy how it [would] go with the [Crown] Treasurer in this ...

Who was to fetch the cipher stands on the facing page, not read here. *Ihm nichts Gutes bewust seyn* is to know of nothing good on one's own account; it is rendered here as "a bad conscience". "Would" is on the next page. The Crown Treasurer in March 1683 was Jan Andrzej Morsztyn and the Crown Grand Chancellor Jan Wielopolski. *Krokau* is presumably a von Krockow.

## How it was read

1. The page was chosen from Mike German's list of the coded pages of the four volumes: a right-hand page from the 1680-83 volume, the same volume and key as two pages already read. His rough transcription of the page and its decode with the key were seen by the coordinating session before the freeze, and so was the page itself with the decipherment between its lines. The readers had none of this.
2. The rules were written down before any reading, in the session's notes and not in this repository: which page is counted, how the first reading of a group is chosen, how the two words split at the page turns count, and that nothing is added after the count is seen.
3. Two AI sessions each transcribed the page from the image alone, with no key and no other file: `blind/A.txt`, `blind/B.txt`. Their first readings agree at 608 of 616 groups. A third read the six lines where they differed: `blind/C.txt`.
4. The text was frozen before decoding: `transcription.txt`, SHA-256 `37cdb69ea566306f42e5d960e38961fdbf4c40faf2398f599dc6a5079c099483`, and `edges.txt`, SHA-256 `525d80cf94ab89fea65479d352df07449275634c73fac92c98c198ad5efed139`.
5. `key.tsv` was applied, with the two values of `key-corrections.tsv` exchanged. Where a reader's other reading gave the word the sentence needs and the first reading did not, that one was taken (6 places, `edits.tsv`, kind `alt`): *demselben*, *möglich*, *vierzehen*, *ernstlich*, *weil*, *Freund*. At *vierzehen* the first reading gives a word as well (above). Four groups give the word only with one digit changed against what the readers saw (kind `slip`).
6. Mike German's one-pass transcription, made by a model reading strips of the page, has 616 groups and agrees at 606 of the 616 here. At three of the six second readings taken he has the reading taken (103, 235, 43), at two the first reading (93, 63), and at *weil* a third reading (259). At the four slips and at the holes *gechrieben* and *tausend* he has the same digits as the readers.
7. The readers were told to leave out the decipherment between the lines when deciding a digit, but it is on the crops they worked from and they wrote it down, so they were not blind to the German. The freeze shows only that no digit was changed afterwards.
8. Printed editions: Google Books and the archive.org full text were searched on 10 December 2026 for the names and phrases of the page ("Dörffler" with Warschau, 1683, Morstin, Chiffre; "Schatzmeisterin" with Chiffre; "Morstin" with "Chiffre" and "ins Feuer"; "Cron Schatzmeister" with "Chiffre" and "verbrandt"; "Dörffler" with Krockow; Morsztyn 1683 with szyfr). No edition or quotation of this despatch was found.
9. Another model, Gemini 4 Neon, reviewed the files against the image, read-only. Before opening any file it read 36 groups from the image (the first twelve of lines 4, 19 and 27) and the group at the fold of the facing page. They agree with the frozen text except that it put 220 before 229 at the sixth group of line 19, and it saw a single 9 at the fold. It confirms the arithmetic and that every `alt` reading is one a reader gave, and judges none of the ten edits unnecessary. Its findings taken up here: *Partisant* is a hole; *desssen* and *Ambassadur* belong in the table; nothing between the lines is struck out at `rar`; the scan shows nothing of a second digit at the fold; and the clear words *Es sagte*.

`uv run python dorffler-1683-03/verify.py` checks the hash, every edit, that the letters of `words.txt` are exactly what the key gives, the whole-word slip test, and the counts in `counts.json`. `variants.py` checks the hash of `edges.txt` and prints the table above. Whether a word is marked as a hole is a judgement neither can check.

Not checked: Morsztyn as Crown Treasurer and Wielopolski as Crown Grand Chancellor in March 1683 are from general knowledge and were not looked up in a reference work. "A bad conscience" for *ihm nichts Gutes bewust seyn* is the translator's rendering.

## Files

`transcription.txt` frozen text; `edges.txt` the frozen groups either side of the page; `blind/A.txt`, `B.txt`, `C.txt` the readers' files, with their readings of the hand between the lines; `blind/consensus.py` the majority rule; `key.tsv` the key (Mike German's transcription); `key-corrections.tsv` the two exchanged values; `edits.tsv`; `words.txt`; `decryption.txt`; `counts.json`; `verify.py`; `variants.py`.

Sent to Cyphersolver as [pull request #2705](https://github.com/dbourdeau/cyphersolver/pull/2705).

## Open

- The five words that do not read. The second digit of the group before *use* is in the binding; only the volume itself could show it.
- The sixth group of line 19 (*weil*), crossed by descenders; the ink-filled digit in line 4 (*daneben*); and 735 or 235 in line 8 (ten days or fourteen).
- Whether *Ambassadur* and *desssen* are spellings or slips of encoding.
- Nobody has yet proofread the transcription against the image.
- The cipher on the facing page (image 326 left) and the next (image 327 left), which say who was sent for the cipher and whose letter the King holds.
- Whether the key sheet itself has 223 as *wie* and 225 as *wir*. Only a transcription of it was used.
