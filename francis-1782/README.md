# Philip Francis to Gerard Gustavus Ducarel, London, 17 January 1782

**Blocked, 30 December 2026: not read.** Three short runs of numbers, 43 in all, need the key, which may be
among Francis's papers at the British Library. Cyphersolver lists the letter as catalogue 13115
([issue #4901](https://github.com/dbourdeau/cyphersolver/issues/4901)).

## The cipher

Parkes and Merivale, *Memoirs of Sir Philip Francis* (1867), vol. 2, pp. 214-216, printed from Francis's
letter-book ([archive.org scan](https://archive.org/details/cu31924088024447), leaves n227-n229). The numbers in
[`ciphertext.txt`](ciphertext.txt) were read from the page images.

| Run | Page | Numbers | Context |
|---|---|---|---|
| R1 | 214 | 24 | after "Your letter of January 6, 1781, is received." |
| R2 | 215 | 7 | in a French passage about "un gouverneur" (108 27, "écossais"), before "; ainsi vous n'avez qu'à choisir" |
| R3 | 216 | 12 | "in what contempt and abhorrence, …, that court is held" |

The 43 numbers use 34 different values. Only eight repeat: 1 three times, and 9, 13, 26, 37, 57, 64 and 95 twice.

The edition explains these name codes: 12 the Company, 17 Hastings, 21 Parliament, 22 Court of Directors,
23 Impey, 31 Barwell, 79 the King, 108 27 écossais, 112 Chambers, 119 Francis, 120 Lord North. It leaves 11, 29
and 121 unexplained.

Ducarel used the same codes in his letter to Francis of 27 July 1782 (Francis MSS. No. 53, quoted by Weitzman,
p. 165 note): 17 is Hastings and 119 Francis, and 14 is Macpherson.

## Francis's earlier cipher, 1774-1776

Sophia Weitzman, *Warren Hastings and Philip Francis* (1929), prints passages in Francis's cipher with their
meaning ([archive.org scan](https://archive.org/details/in.ernet.dli.2015.278456)). They are collected in
[`sister-1774-1776.txt`](sister-1774-1776.txt), read from the page images.

It is the same kind of cipher, but **its key does not fit 1782**: there 17 is the letter l, 23 is e, 31 is u,
12 is i and 22 is d, and in 1782 all five are names or institutions. Setting numbers against plaintext gives:

| Letter | Numbers | Letter | Numbers | Letter | Numbers |
|---|---|---|---|---|---|
| a | 2, 34, 43, 68 | i | 6, 12, 89, 90 | r | 26, 52 |
| b | 10, 20 | k | 21 | s | 29, 58, 88 |
| c | 15, 30 | l | 17, 51 | t | 27, 74 |
| d | 11, 22 | m | 1, 19 | u | 31, 60, 86, 87 |
| e | 16, 23, 32, 73 | n | 3, 13 | v | 33, 66 |
| f | 9, 18 | o | 7, 35, 37, 53, 55, 70 | w | 38 |
| g | 14 | p | 25 | y | 62 |
| h | 8, 85 | | | | |

77 is Bengal, 69 Hastings, 71 Barwell and 133 Clavering, though 69 stands where Clavering is wanted in the
passage about Monson. 20 stands for d as well as b in two passages, perhaps a slip for 22. Meaningless numbers
are common at the beginning and end of a passage and also occur inside one.

Two things carry over to 1782 if Francis kept his habits: a common letter has several numbers, and some of
the 43 numbers may mean nothing.

## What was tried

A word-pair model of English was built from Parkes and Merivale, *The Francis Letters* (1901) and Weitzman, and
used to search for readings in which a repeated number always gives the same letter.

- **Guesses for all three runs together.** 480 pairs of guesses for R2 and R3 were each tried with every reading
  of R1 the model could find; 373 pairs contradict themselves. None of the others gave a convincing R1.
- **The comparison that settles it.** With R3 fixed as "by all mankind", "I shewed it Burke Mansfeild" fits R1,
  and scores -39.2. Nonsense that fits the same letters ("at the establishment being") scores -19.9. The model
  ranks nonsense above sense, so the numbers alone cannot confirm a reading.
- **R1 or R3 without a guess for the others.** Both searches ran out of time, with no result.

The searches allowed one meaningless number at the end of R1 and none anywhere else.

These guesses came up and have nothing else behind them:

- R3 "by all mankind"; "by all parties" is as long.
- R1 "I shewed it … Mansfeild", with five letters open and an unusual spelling. With "by all mankind" it agrees
  on 95 = m, 1 = n and 37 = i.
- R2 "italien", which needs 13 = a, against 13 = e in "Mansfeild".

Searched for more passages in this cipher, none found: both volumes of Parkes and Merivale and both of
*The Francis Letters*. Not searched: *Bengal Past and Present*, and other printed letters to Ducarel of 1781-1783.

## Where the key may be

Weitzman's note on the numbers says: "The 'decipher' is among the Francis MSS. No. 62." She was writing about the
1770s letters, so No. 62 may hold only the earlier key. **The right key has 17 = Hastings, 23 = Impey and
31 = Barwell.** Next best is No. 53, with Ducarel's letters of 1782: more text in the same cipher.

The papers are now the Francis Collection at the British Library, Mss Eur C8, D18-25, E12-47, F5-17 and G4-8
([catalogue record](https://searcharchives.bl.uk/catalog/032-002264859)). The record links to no digital images and
does not say which volumes were Nos. 53 and 62. Kaye and Johnston's 1937 catalogue of the European manuscripts
describes the collection and should; no online copy was found on archive.org.

Copies: the Library's 2025/26 price list has £27.70 for the first photograph and £7.25 for each further one from
the same volume, delivered 30 working days after payment. An order needs the shelfmark and folio numbers. Readers
may photograph the papers themselves in the reading room. Nothing has been ordered and nobody has been asked.
