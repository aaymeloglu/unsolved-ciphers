# Prospero da Camogli leaves for Constance and Berne, 22 April, probably 1479

**Deciphered from the ciphertext alone, 1 January 2027: 270 of 298 cipher words (90.6%).** An unnamed agent warns an unnamed lord about Prospero da Camogli, who has gone off against the emperor's will and is expected in France. The letter is in Italian with passages in Latin. Twenty-three of the 28 holes are ten signs for names and titles, for which no key is known.

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 130; [DECODE R5430](https://de-crypt.org/decrypt-web/RecordsView/5430), image with a login; Cyphersolver catalogue 2399. Twenty-two lines, 1,277 signs, all in cipher, without word division. The image may not be shared and is not here. The transcription is ours.

[Italian reading](reading_r5430.md) · [English](translation_r5430.md) · [signs](transcription_r5430.txt) · [key](key.tsv)

## What it says

Prospero left on the 14th of the month for Constance and Berne. A mile out he left his baggage in an abbey and went off against the emperor's will. He has spoken bitterly against the person addressed and means to repeat it to a ruler in France. The ambassador there should get in first, with two stories: that Prospero called this ruler unstable and a breaker of promises, and that he wanted certain people won over before the ruler could buy them. The writer then warns of a plan to split a league and punish its members one by one, and quotes *virtus unita fortior est ipsa dispersa*.

## Who and when

**Prospero** is Prospero Schiaffino, called da Camogli or de Camulis, Francesco Sforza's envoy to the Dauphin in 1460-61 and later in the service of Frederick III. Duke Galeazzo Maria drove him out of Milan (B. de Mandrot, *Dépêches des ambassadeurs milanais en France*, vol. 1, 1916, note to letter 1).

**The year is an inference.** The letter gives only 22 April. J. Schlecht (*Andrea Zamometić*, 1903) lists the instructions for Prospero as papal envoy to the emperor in the dispute over the see of Constance, and dates them to the beginning of 1479. Mandrot adds that Prospero used the mission to stir up the Swiss against Milan, and that on 2 April 1479 the emperor made him consul of the German nation at Genoa. A journey from the emperor to Constance and Berne on 14 April fits that spring. Papal envoys wrote from Graz in January 1479, by Schlecht, which would suit *Gret[z]* as the place of writing.

**The writer and the person addressed** are not named. The writer sits at or near the emperor's court, and the person addressed has an ambassador in France.

## The cipher

Fifty signs stand for letters, one to four for each letter, with one sign for *tt*. Ten more stand for names and titles. `<flag>` is the title of the person addressed, `<Aloop>` a ruler in France, and `<rings>` fits the Swiss. None of these is counted as read.

Two copies were made separately from the image before anything was solved. They agree at 1,271 of 1,278 positions. The homophonic solver in `cipherkit`, with an Italian letter model and no word division, gave continuous Italian from either copy. About ten rare signs then took their value from the words around them, and the places where the copies differ were settled on the enlarged image.

| Check | Result |
|---|---|
| Solver score on the letter | 151.5 |
| Same signs in five shuffled orders | 56.6 to 58.4 |
| Letter signs whose final value came straight from the solver | 98.5% |
| Key from the first half alone, tried on the second | 583 of 602 signs right (97%) |
| Key from the second half alone, tried on the first | 597 of 639 signs right (93%) |

`verify.py` checks the signs, the key, the reading and the count. `controls.py` repeats the table and needs the Italian corpus (`uv run python -m cipherkit.corpora fetch it`).

## Doubts

- *quatorde[c]e* (line 2) has a blotted sign, *l'altr[o]* (line 17) a hole in the paper, and *haver[e]* (line 18) a blotted or struck sign. The last letter of *denar[i]* (line 12) is not written.
- *Gret[z]* (line 20) ends in a sign that stands nowhere else.
- `<ohash>` (line 4) could be a rare letter sign and not a name.
- `Bx` and `8x`, both *e*, may be one sign.
- No person has compared the signs with the image.

## Review

Gemini 4 Neon (an AI model, through `agy`) applied the key by hand to four rows (lines 2, 8, 13 and 19) and got the reading each time. It compared five rows (lines 4, 8, 12, 16 and 18) with the image and found no wrong sign. It corrected the English in eight places, among them *però* (“therefore”, not “but”), *dare questi obiecti al dicto* (charges brought against Prospero, not put to Prospero) and *andato dal* (gone to, not away from), and one accent in the Italian. The count did not change. It did not compare the other seventeen rows with the image. It takes the blotted sign in line 18 for a cancelled one, which would leave *haver* whole; it stays a hole here.

## Earlier work

Cyphersolver's catalogue 2399 had this letter as unread, and notes that no key sheet in the same box uses these signs. The text was searched on 1 January 2027 in Mandrot's *Dépêches* (vols. 1 to 3), Gingins-la-Sarra's *Dépêches* (two vols.), Schlecht, Google Books and the Internet Archive, and not found. The *Calendar of State Papers, Milan* was not searched, nor the key register Albertoni 97 in Cremona. Five more letters in the same box, R5425 to R5429, appear to use the same signs and have not been tried.

Submitted to Cyphersolver on 1 January 2027 as [#6054](https://github.com/dbourdeau/cyphersolver/pull/6054), target `r5430`.
