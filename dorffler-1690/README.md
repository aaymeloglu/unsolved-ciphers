# Simon Dörffler to Charles XI of Sweden, Warsaw, 14 February 1690

Riksarkivet, Stockholm, Diplomatica Polonica, SE/RA/2115/I/19/103 (R0003597), [image 17](https://sok.riksarkivet.se/bildvisning/R0003597_00017), right-hand page: the closing page of a despatch to the King that opens on [image 16](https://sok.riksarkivet.se/bildvisning/R0003597_00016) and ends here with the place, the date and Dörffler's signature. One cipher passage of 7 lines, 119 code groups, four of them in the margin. The rest of the despatch (image 16 right and image 17 left, looked at in overview) is in clear, so this is all of its cipher. The images are public domain at Riksarkivet and are linked, not kept here.

The cipher is Dörffler's numeric code. Its original key survives (Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German, CC BY 4.0) and is applied here with two of its values exchanged (223 and 225), as for [the closing page of 18 June 1683](../dorffler-1683/), where the grounds are set out, [the passage of 9 December 1684](../dorffler-1684/) and [the despatch of 22 July 1689](../dorffler-1689/).

## Result

Verified: 50 of 50 cipher words. No digit of the transcription is changed, no reader's second reading is taken, and no word is left that does not read. The count follows Cyphersolver's rule ([CONVENTIONS.md](../CONVENTIONS.md) section 7). The Stockholm clerk's decipherment stands between the lines of the page, so the text was not unknown: what is new here is the transcription, the count, and the places where the cipher as written departs from his.

Two things the figure rests on:

| | words | share |
|---|---|---|
| as read here | 50 of 50 | 100% |
| with the marginal groups read where they are written, not after 157 | 47 of 51, or 49 of 51 | 92.2%, or 96.1% |
| with the key file as it stands (223 *wir*, 225 *wie*), no slip counted | 47 of 50 | 94.0% |
| with the key file as it stands, 225 for 223 in the two *wird* counted as one-digit slips | 49 of 50 | 98.0% |

**The marginal groups.** Four groups, 211.119.127.28 (*von Posen*), are written in the left margin beside the third cipher line, divided from its first group by a tall bar. Above that line, over the gap between its fifth and sixth groups (157 and 215), stands a hash sign. Both readers described that sign and its place from the image, each on their own, before any decoding. It was fixed beforehand that the groups go where a sign both readers name puts them, and otherwise stay where they are written. With them after 157 the line reads *dem Woywoden von Posen und dem von Plotzk*, which is also the order the hand between the lines has.

What the image does and does not show about the sign: it is as dark as the numbers, but its strokes are finer than theirs. A pale thin line, like those the hand between the lines draws elsewhere on the page, runs through it, and that hand's words stop before it and go on after it. Which was drawn first the image does not show. The sign may be the writer's own mark of insertion, or a mark the decipherer at Stockholm made where the marginal groups came in. No second hash stands beside the marginal groups, only the bar. That the sign refers to them is an inference.

Read in the order of the page, the groups fall inside *dem* (*de von Posen m Woywoden*). The count fixed beforehand took *de* and *m* as the two words that do not read: 49 of 51 (`margin_as_written.py`). The rule asks for a word "in its place in the sentence", and by that *von* and *Posen* do not count either: 47 of 51, under the bar. Both reviewers count it so. The page is therefore read in full if the four groups belong after 157, and read in part if they do not.

**The key.** 223 occurs once (*wie*) and 225 twice (*wird*, 225.17). The exchange is not made for this page: it was found on the 1683 page and checked there against every use of the two codes in the four volumes.

If *Cron Feldtherr* and *Cron Marschalck* are each counted as one word the figures are 48 of 48.

The transcription is by AI sessions; no person has compared it with the image.

## Reading

Clear words on the page are in italics; they follow Mike German's rough transcription, are loosely read, with spelling and punctuation evened out, and are not part of the count. The spelling is lightly normalised: nouns are given capitals and *konnen* its umlaut (both readers saw two ticks over the group for *ko*). The square brackets in *p[ræ]tendirenden* mark letters hidden in the binding of the facing page.

> *Undt solange die Volhynier von der p[ræ]tendirenden Circumscription der Feldherren nicht abstehen, ist schlechte Hofnung zu machen, daß dieser Reichßtag zum Schluß gelangen werde.* Hier liegt nun der Cron Feldtherr mit den Sapiehern, dem Cron Marschalck, dem Woywoden von Posen und dem von Plotzk, wie auch noch andern mehr unter der Decke. Gros Wunder wird es seyn, wo der König diesen allen durch den Sinn fahren und den Reichstag wird zum Ende bringen können. *Welcher gestalt dürffte auch die Heyrath des Printzen Jacobi zurück gehen.*

*Sapiehern* is the dative plural of *die Sapieher*, the usual German for the Sapieha family at the time ("denen Sapiehern" in the *Theatrum Europaeum* and in Lengnich's *Polnische Geschichte*, 1741). The hand between the lines has the same words in the same order in its own spelling (*Marschall* for *Marschalck*, *Poßen*, *groß*, *wirdt*). Its word for the Sapiehas is crossed by a descender and may be *Sapiehen* or *Sapiehern*.

## Translation

And as long as the Volhynians do not give up the limiting of the hetmans' powers that they demand, there is little hope that this Diet will come to a conclusion. Here the Crown Hetman is now in league with the Sapiehas, the Crown Marshal, the Voivode of Posen and the Voivode of Płock, and with others besides. It will be a great wonder if the King can thwart them all and bring the Diet to its end. In that case the marriage of Prince James might fall through as well.

*Unter der Decke liegen* (to lie under one blanket) is to act in secret concert, and *einem durch den Sinn fahren* is to cross someone's purpose. Posen is Poznań and Plotzk is Płock. Prince James is the King's son Jakub Sobieski.

## How it was read

1. The page was chosen from Mike German's list of the coded pages of the four volumes: a right-hand page holding the whole cipher of its despatch, from volume 19/103, for which no reading with a count had been made. The image was looked at before the choice. His rough transcription of the page and its decode with the key were seen by the coordinating session before the freeze; the readers had neither.
2. The rules were written down before any reading: which page is counted, how the first reading of a group is chosen, where the marginal groups go and what it costs if no sign places them, and that nothing is added after the count is seen.
3. Two AI sessions each transcribed the cipher lines from the image alone, with no key and no other file: `blind/A.txt`, `blind/B.txt`. Their first readings agree at all 119 groups, so no third pass was made. Reader B allows a second reading at two groups (25 or 75, 47 or 41); both first readings give the word.
4. The text was frozen before decoding: `transcription.txt`, SHA-256 `324c393feaed269482317406edfb203f7916cb2710e019896f7371f8399197ea`.
5. `key.tsv` was applied, with the two values of `key-corrections.tsv` exchanged. No edit was needed: `edits.tsv` is empty.
6. Mike German's one-pass transcription, made by a model reading strips of the page, agrees at 117 of 119 groups. He has 186 for 156 (*der*) and 31 for 81 (*fa*); neither of his readings gives a word.
7. The readers were told to leave out the line of decipherment above the numbers, but it is on the crops they worked from, so they were not blind to the German; the freeze shows only that no digit was changed afterwards.
8. Printed editions: Google Books and the archive.org full text were searched on 10 December 2026 for the names and phrases of the page ("Dörffler" with Warschau, 1690, Reichstag, Sapieha; "Sapiehen" with "unter der Decke"; "Cron Feldherr" with "Woywoden von Posen"; "Printzen Jacobi" with Heyrath; "Gravelle" with "du Taille"). No edition or quotation of this despatch was found.
9. Another model, Gemini 4 Neon, reviewed the files against the image, read-only. Before opening any file it described the four marginal groups, the bar beside them and the hash above the gap between 157 and 215, and read 24 groups from the image (the first twelve of lines 1 and 3); all agree with the frozen text. It recounts 50 of 50, would mark no word as a hole, and confirms the four counts of the table. The description of the sign's ink above and the count of 47 of 51 are its.
10. A third model, through Codex, was asked about the sign only, read-only, and described it from the image before opening any file: the same four marginal groups, the bar, no second hash beside them, and the hash above the gap between 157 and 215. It leans to the writer of the numbers for the hash and to the decipherer for the line through it, without being able to tell which was drawn first, and it counts 47 of 51 for the order of the page.

`uv run python dorffler-1690/verify.py` checks the hash, that the letters of `words.txt` are exactly what the key gives, and the counts in `counts.json`. Whether a word is marked as a hole is a judgement it cannot check.

Not checked: Prince James as Jakub Sobieski is from general knowledge and was not looked up. The renderings of *unter der Decke liegen* and *einem durch den Sinn fahren* are the translator's.

## Files

`transcription.txt` frozen text; `blind/A.txt`, `B.txt` the readers' files; `blind/consensus.py` the majority rule and the place of the marginal groups; `key.tsv` the key (Mike German's transcription); `key-corrections.tsv` the two exchanged values; `edits.tsv` (empty); `words.txt`; `decryption.txt`; `counts.json`; `verify.py`; `margin_as_written.py` the count in the order of the page.

Sent to Cyphersolver as [pull request #1750](https://github.com/dbourdeau/cyphersolver/pull/1750).

## Open

- Whether the hash sign above the third line refers to the marginal groups, and whose it is.
- Nobody has yet proofread the transcription against the image.
- A thin stroke after the last group of the first line, at the edge of the page, is left out of the transcription. As a 1 it would be a null.
- The rest of the despatch is in clear and is not transcribed here.
- Whether the key sheet itself has 223 as *wie* and 225 as *wir*. Only a transcription of it was used.
- The other cipher pages of volume 19/103 (images 33 to 36).
