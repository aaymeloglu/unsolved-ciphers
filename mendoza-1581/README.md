# Pedro de Mendoza, Genoa, to Philip II, 1581: three letters in cipher

Archivo General de Simancas, Estado, legajo 1414, nos. 4, 54 and 93 (PARES: [no. 4](https://pares.mcu.es/ParesBusquedas20/catalogo/description/3549587), [no. 54](https://pares.mcu.es/ParesBusquedas20/catalogo/description/3550149), [no. 93](https://pares.mcu.es/ParesBusquedas20/catalogo/description/3550453)). Pedro de Mendoza was the King's ambassador to the Republic of Genoa. PARES catalogues the three as *cifrada*, and they belong to Cyphersolver catalogue 754. The images are on PARES and are linked, not kept here.

## Result

| Letter | Signs | Cipher words | Read | |
|---|---:|---:|---:|---|
| [No. 4, 7 January 1581](1414-004/reading.md) | 778 | 416 | 405 (97.4%) | verified |
| [No. 54, 29 April 1581](1414-054/reading.md) | 614 | 315 | 312 (99.0%) | deciphered |
| [No. 93, 4 August 1581](1414-093/reading.md) | 1,738 | 886 | 856 (96.6%) | deciphered |

Words are counted by [CONVENTIONS.md](../CONVENTIONS.md) section 7. Nineteen of the 44 words not counted, four in no. 4 and fifteen in no. 93, read if the sign is taken as another AI reader saw it. No person has compared the transcription with the images.

**No. 4 had a decipherment.** PARES records one as no. 7 of the same legajo. It has not been consulted. PARES lists no decipherment of nos. 54 and 93, and none was found in print; it lists no. 55 as a duplicate of no. 54.

## What the letters say

**No. 4.** An agent of the Duke of Anjou, whom Mendoza calls Alençon, is in Genoa under cover, trying to raise money on jewels and offering sureties in Lyon and Venice. He has been in England several times "to give good words to that Queen", and says that Alençon means to tour Saluzzo in disguise and wants to break into war, but that his brother the King holds him back for fear of him. One of the two people he approached told Mendoza everything and sent the man away without a loan.

**No. 54.** Things in Genoa go on "with their shivers". The Count of Vimioso had raised hopes in France that Dom António was safe and would soon arrive with jewels worth a great sum; now that this has proved false, many clear themselves by speaking ill of him. A French personage has passed through to Mirandola with eight horses. A man of the Grand Duke of Tuscany spent three days secretly inspecting the city and coast, the pretext being public health, before the Signoria knew. Mendoza thinks it dangerous that the Signoria is undoing the criminal Rota and taking justice into its own hands.

**No. 93.** The Republic has banished Nicolò Fabiano, the King's postmaster in Genoa, to please its own postmaster and Marco Antonio Sauli. Mendoza protests to two envoys and then to the Senate, and two hours later the banishment is lifted. He names those who took his side, among them Gian Andrea Doria, and asks that all despatches of the King's ministers go through the King's postmaster and that the office never be given to the Republic's man. He would rather it were not known that he had written this.

Carlos Carnicer and Javier Marcos tell the story of Fabiano's banishment and return, with Sauli as his rival, in *Espías de Felipe II* (Madrid, 2005). Only search extracts of the book were seen, not its notes, so whether it draws on this letter is not known.

## The key

The cipher is the one S. Tomokiyo prints as Philip II's [Cp.30](https://cryptiana.web.fc2.com/code/spanish3.htm), after Devos. [`key.tsv`](key.tsv) is Brice Dudout's table of it, made for a Genoa letter of 1580 ([Cyphersolver, genova1580](https://github.com/dbourdeau/cyphersolver/tree/main/targets/genova1580)). A number or letter gives a consonant or a vowel. The mark after it gives the vowel that follows, the mark above it closes the syllable, and two dots double the consonant.

[`key-additions.tsv`](key-additions.tsv) has the six values these letters add: `.7` *ch*; `30` underlined *bl*, on the pattern of the other underlined numbers; the code words `60` *república* and `88` *señoría*; and `8` and `3` under a flourished bar, which are the figures themselves.

**107**, in no. 93, is a code word not in the table. Genoa granted to 107 the right to keep its post to Rome in the city. In the 1577 Genoa table 108 is *su magestad* and 109 *su alteza*, so *su santidad*, the Pope, would fit. It is left as a hole.

## Transcription

Two AI readers transcribed every line without knowing the text or the key. A third read the lines where the first two differed or the text did not read, 73 of the 189. Where two agree, their sign is taken; otherwise the first reader's. [`merge.py`](merge.py) does this, and `doubts.tsv` in each folder lists every place where they differ: 20 in no. 4, 4 in no. 54 and 69 in no. 93.

In no. 93 the commonest doubt is between the shapes of *g* and *q*. The merged text has *agil* three times for *aquí*, and *gilsimos* and *gilriendole* for forms of *querer*; these count as holes.

- `transcription.txt`: the frozen signs, line by line. The line name gives the PARES image and the line on it. `<...>` is clear text.
- `words.txt`: the key's output divided into words. `?` marks a hole and `^` a hole that reads with another reader's sign.
- `reading.md`: the Spanish, punctuated, with an English translation.
- `verify.py`: checks the frozen hashes, that `words.txt` is exactly what the key gives, and the counts.

The clear passages of nos. 54 and 93 are read loosely and are not part of the count.

## Sources searched

On 30 December 2026: Google Books for phrases and names from the three letters, and Cyphersolver's folders, pull requests and issues for legajo 1414. The printed Simancas catalogue *Papeles de Estado: Génova* summarises the volume's contents without giving texts.
