# Two commissioners at Breisach, 18 August 1634

A Spanish letter of eleven pages, about two fifths of it in cipher, to a correspondent addressed only as *V.S. Ill.ma*. Two men sign it, one in Italian (*Ant. Christanell[?o]*; the ending is doubtful) and one in Spanish, whose signature has not been read. It reports on the inspection of the fortress's stores ordered by S.A. Munich, Bayerische Staatsbibliothek, [Clm 10406, no. 215](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=697) (Collectio Camerariana), images 697 to 707; `breisach1634` at Cyphersolver.

## Result

**Substantially deciphered: 692 of 878 cipher words (78.8%), and 6 more probable (79.5%).** The letter reads as connected Spanish from beginning to end, with gaps. Spanish and English: [`reading.md`](reading.md).

Of the 186 words that are not read:

- **99 are a single sign without a value.** Most are code numbers above 100 and crossed or drawn signs (204, 137, +99, +150, +151, X, #), which stand for people, offices and places; the rest are signs lost in the binding. Nothing else in the cipher is known to survive that would name them.
- **The other 87 are spoiled words**, six of them probable: the last signs of many lines on the left-hand pages disappear into the binding, and some words have a sign the clerk or the readers got wrong. The sense usually shows the word, which is then printed as `[?word]` in the reading.

Neither can be mended from the published images, so the letter stays below the 85% at which this repository calls a letter deciphered. A list of the code names, another letter in the same cipher, or the volume opened flat would move it.

## What the letter says

The writers put the order for a general inspection to the council at Breisach. Nobody supports it. The members say that it harms their reputation, blame sinister reports, and warn that the townspeople will stop laying in stores. The Statthalter says that he and his brother have spent a great deal, and that if he is not repaid the 2,000 florins he gave to the mint he will ask for a passport and leave.

The inspection finds almost nothing: in the house of the *Schamburges* 40 *somas* of wine and 50 measures of grain, and in the townspeople's houses nothing of importance, "for they must have hidden it all". The letter supposes that the stores were sold, hidden, or are being brought out little by little. A raid near Colmar has brought in 515 cows, which gives meat for more than two months. The commissioners refuse to put the money they hold into the garrison's chest. The writer, who passes here from "we" to "I", sums up the quarrels among the chief men, thinks none of them has knowingly done wrong, and asks for someone who knows the language to take over.

*Schamburges* is probably the Schauenburg family; the letter itself does not explain it. Vander Galien found the other side of the quarrel in print: on 3 August the Margrave of Baden complained that the commissioners would only read their instructions aloud ([Ruppert, p. 344](https://books.google.com/books?id=t_gtAAAAYAAJ&pg=PA344), cited from [his notes](https://github.com/dbourdeau/cyphersolver/blob/main/targets/breisach1634/NOTES.md), not seen here).

## Earlier reading

[Craig Vander Galien](https://github.com/dbourdeau/cyphersolver/pull/1866) transcribed the letter for Cyphersolver and recovered most of the key (merged 11 December 2026, 421 words supported, filed as not read). This work starts from that key. Two things changed it:

- In the published transcription a 2 with a mark underneath is regularly taken for a 7: 20, 25, 27, 28 and 82 for 70, 75, 77, 78 and 87, and likewise 32 and 62 for 37 and 67.
- With those figures corrected, the whole table runs in alphabetical order, which fixes the values that were still open or wrong.

## The key

[`key.tsv`](key.tsv); `:` after a number means a dot or dots written underneath.

| Numbers | Value |
|---|---|
| 1-12 | vowels: 1-2 e, 3-4 i, 5-6 o, 7 u, 9-12 a |
| 13-64, no mark | single letters in alphabetical order: 13-14 b, 15-16 c, 17-18 d, 19-21 e, 22 f, 23 g, 25-28 i, 31-32 l, 33-34 ll, 35-36 m, 37-38 and 40 n, 39 ñ, 41-42 o, 43-44 p, 45 q, 47-48 and 50 r, 51-52 s, 53-54 t, 55-56 u, 59-61 y, 64 j |
| 65-99, no mark | rows of five, *a e i o u*: 65 b, 70 c, 75 d, 80 f, 85 g, 90 h, 95 ch |
| 10-49, marked | rows of five, *a e i o u*: 10 l, 15 m, 20 n, 25 r, 30 s, 35 t, 40 x, 45 z |
| 50-64, marked | rows of five: 50 al el il ol ul, 55 am em im om um, 60 an en in on un |
| 81-84, marked | 81-82 que, 83-84 de |

A few places in the rows do not occur in the letter and are left out of `key.tsv`. Six signs stand for words that the sentences fix: 125 *enemigo*, +41 *por*, +43 *para*, +48 *aqui*, +119 *grande*, +135 *dinero*. Now and then plain letters stand among the numbers; they are written with an apostrophe in the transcription.

A 7 with a bar through it stands three times where the sense wants *para* (698-09, 702-12, 705-18). It is left without a value.

As a check, 38% of the letters fall in Spanish words of five letters or more. Sixty tables of the same build with their values dealt at random give 2.2% on average and 4.9% at best ([`control.py`](control.py)).

## Transcription and doubts

Two AI readers took the numbers from enlarged strips without seeing the key, each other's work or the published transcription; a third read the 108 lines where they differed. The two agree on 94 to 97% of the signs, page by page. Their files are in [`readers/`](readers). [`transcription.txt`](transcription.txt) takes the majority and keeps the other readings after a slash. It was fixed before the words were counted, but not before the key was known: words in clear, and lines where all three differed, were settled by eye from the image by someone who had the key.

The seven places where a second reading was taken are in [`edits.tsv`](edits.tsv); the words that rest on them are probable or holes, never read. Two are weak on the image: 698-04 (38 for 31, *esto*) and 703-22 (13 for 12, *lo*). Every hole is marked `?` in [`words.txt`](words.txt). The 52 holes whose signs are all present were compared once more with the scans on 31 December 2026, and the figures stand.

- 697-12 has *fe* (81) where the sense wants *que* (81 with a mark). It counts as a hole.
- 698-06: *utiles*, after *fuera las bocas* at the end of the line before. The idiom is *bocas inútiles*, and the sign for *in* would have stood in the binding. It counts as a hole.
- *Moestras* (697-08), *ne* (698-22) and *bestiames* (702-15) look like Italian coming through and are counted as holes; *zora* for *zorra* (705-05) is counted as read.
- 700-23: *uino hay ya muy poco*. A *no* before *hay* was seen in no reading.
- 704-23/24: *es[pi]ritu su[fi]ciente* has wrong or missing signs in both words.
- *Soma* and the damaged *firteles* are taken as the German measures *Saum* and *Viertel*, and *7 bazos la mosa* as 7 batzen the *Maß*.

## Searched in print

Google Books and the full texts at archive.org, 31 December 2026: *sabría luego el enemigo*, *temiendo ser despojados cada día*, *chupar el dinero que ha quedado*, and Cristiani or Christanello with Breisach or Brisach and 1634. Nothing from this letter, and nothing on its writers, was found.

## Review

Reviewed on 31 December 2026 by Gemini, through Google's `agy` tool, in two separate runs. In the first it read twelve lines chosen at random from the images alone, without the transcription: 157 of our 161 signs came out the same, and none of the four differences changes a word that is counted as read. In the second it had all the files. It changed the following:

- 83 with a mark was *por* in our key. All twenty places want *de* (*hombre de bien*, *el que huuiere de suceder*), and it is now *de*.
- Words cut wrongly were joined or divided: *[cu]ydado*, *[fu]ndado*, *a si[do]*, *yr a*, and the plurals of code names.
- Several words counted as read are now holes, among them *peor* written *por* (705-24).
- The two signatures, the key table above and about fifteen places in the English were corrected.

The count went from 701 of 886 to 692 of 878.

## Files

`uv run python breisach-1634/verify.py` decodes the transcription and checks the count. [`decryption.txt`](decryption.txt) is the key's raw output, line by line.
