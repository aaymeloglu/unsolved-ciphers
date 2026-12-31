# Pedro de Mendoza, Genoa, to Philip II, 1581: three letters in cipher

Archivo General de Simancas, Estado, legajo 1414, nos. 4, 54 and 93 (PARES: [no. 4](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549587), [no. 54](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550149), [no. 93](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550453)). Pedro de Mendoza was the King's ambassador to the Republic of Genoa. PARES catalogues the three as *cifrada*, and they belong to Cyphersolver catalogue 754. The images are on PARES and are linked, not kept here. Submitted to Cyphersolver as [#5570](https://github.com/dbourdeau/cyphersolver/pull/5570) on 30 December 2026.

## Result

| Letter | Signs | Cipher words | Read | |
|---|---:|---:|---:|---|
| [No. 4, 7 January 1581](1414-004/reading.md) | 778 | 418 | 405 (96.9%) | verified |
| [No. 54, 29 April 1581](1414-054/reading.md) | 614 | 317 | 314 (99.1%) | verified |
| [No. 93, 4 August 1581](1414-093/reading.md) | 1,738 | 906 | 875 (96.6%) | deciphered |

Words are counted by [CONVENTIONS.md](../CONVENTIONS.md) section 7. The code for *Vuestra Magestad* is two words. Twenty-one of the 47 words not counted, four in no. 4 and seventeen in no. 93, read if the sign is taken as another AI reader saw it. No person has compared the transcription with the images.

**Nos. 4 and 54 had been deciphered by the King's clerks.** [No. 7](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549613) is a clear copy of no. 4, headed *descifrada*. [No. 55](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550155) is a second enciphered copy of no. 54, with the decipherment in the margin. Both were opened only after the readings here were made. They agree with them apart from spelling and two small words in no. 54 (*sea* for *sean*, *en que* for *de que*), and they give the word supplied here at every hole, with *agora* where *ahora* is supplied. No. 7 also showed one hole that had passed as read: *de los* for *dellos*.

**No decipherment of no. 93 was found**, on its own eight images, in print, or among the neighbouring numbers 90 to 94. PARES describes it, and its cover marks it, as a duplicate; the original is not identified. [No. 94](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550792) is the enclosure it announces: a copy of the letter Gian Andrea Doria wrote to the Republic from Torriglia on 2 August 1581, in Italian and in clear. Doria writes of the ban (*bando*) on Nicolò Fabiano and asks for it to be lifted, and he defends the King's right to a postmaster in the city.

## What the letters say

**No. 4.** An agent of the Duke of Anjou, whom Mendoza calls Alençon, is in Genoa under cover, trying to raise money on jewels and offering sureties in Lyon and Venice. He has been in England several times "to give good words to that Queen", and says that Alençon means to tour Saluzzo in disguise and wants to break into war, but that his brother the King holds him back for fear of him. One of the two people he approached told Mendoza everything and sent the man away without a loan.

**No. 54.** Things in Genoa go on "with their shivers". The Count of Vimioso had raised hopes in France that Dom António was safe and would soon arrive with jewels worth a great sum; now that this has proved false, many clear themselves by speaking ill of him. A French personage has passed through to Mirandola with eight horses. A man of the Grand Duke of Tuscany spent three days secretly inspecting the city and coast, the pretext being public health, before the Signoria knew. Mendoza thinks it dangerous that the Signoria is undoing the criminal Rota and taking justice into its own hands.

**No. 93.** The Republic has banished Nicolò Fabiano, the King's postmaster in Genoa, to please its own postmaster and Marco Antonio Sauli. Mendoza protests to two envoys and then to the Senate, and two hours later the banishment is lifted. He names those who took his side, among them Gian Andrea Doria, and asks that all despatches of the King's ministers go through the King's postmaster and that the office never be given to the Republic's man. He would rather it were not known that he had written this.

Carlos Carnicer and Javier Marcos tell the story of Fabiano's banishment and return, with Sauli as his rival, in *Espías de Felipe II* (Madrid, 2005). Only search extracts of the book were seen, not its notes, so whether it draws on this letter is not known.

## The key

The cipher is the one S. Tomokiyo prints as Philip II's [Cp.30](https://cryptiana.web.fc2.com/code/spanish3.htm), after Devos. [`key.tsv`](key.tsv) is Brice Dudout's table of it, made for a Genoa letter of 1580 ([Cyphersolver, genova1580](https://github.com/dbourdeau/cyphersolver/tree/main/targets/genova1580)). A number or letter gives a consonant or a vowel. The mark after it gives the vowel that follows, the mark above it closes the syllable, and two dots double the consonant.

[`key-additions.tsv`](key-additions.tsv) has the six values these letters add: `.7` *ch*; `30` underlined *bl*, on the pattern of the other underlined numbers; the code words `60` *república* and `88` *señoría*; and `8` and `3` under a flourished bar, which are the figures themselves. The unread code `88` in Dudout's Genoa letter of 1580 is the same sign, and *señoría* fits there too. Without the six the counts are 397 in no. 4 (95.0%), 307 in no. 54 (96.8%) and 850 in no. 93 (93.8%).

**107**, in no. 93, is a code word not in the table. Genoa granted to 107 the right to keep its post to Rome in the city. In the table 108 is *su Magestad* and 109 *su alteza*, so *su santidad*, the Pope, would fit. It is left as a hole.

## Transcription

Two AI readers transcribed every line without knowing the text or the key. A third read 73 of the 189 lines, chosen because the first two differed there or the text did not read. Where two agree, their sign is taken; otherwise the first reader's. [`merge.py`](merge.py) does this, and `doubts.tsv` in each folder lists every place where they differ: 20 in no. 4, 4 in no. 54 and 69 in no. 93.

In no. 93 the commonest doubt is the mark after *t*, a cross or a stroke, but it leaves no holes. The one that does is between the shapes of *g* and *q*: the merged text has *agil* three times for *aquí*, and *gilsimos* and *gilriendole* for forms of *querer*; these count as holes.

- `transcription.txt`: the frozen signs, line by line. The line name gives the PARES image and the line on it. `<...>` is clear text.
- `words.txt`: the key's output divided into words. `?` marks a hole and `^` a hole that reads with another reader's sign.
- `reading.md`: the Spanish, punctuated, with an English translation.
- `verify.py`: checks the frozen hashes, that `words.txt` is exactly what the key gives, and the counts.

The clear passages are read loosely and are not part of the count.

Gemini 4 Neon reviewed the work against the images. It read twelve signs before opening the transcription and agreed at eleven. Its review corrected two word divisions (*en senado*, *sin exceso*), restored *ydo*, turned three words into holes (*levo*, *ello* and the *de* of *del rey*), and corrected the translations. In line 9 of the first page of no. 93 it sees the cross that makes *vandido*, "banished", as the second reader did, and Doria's *bando* agrees. The merged sign gives *uondido*, and the word stays a hole.

## The other letters of 1581

PARES catalogues more of Mendoza's letters in this legajo as in cipher, with images. They are not read here. The numbers link to PARES.

- With a decipherment recorded in PARES: [8](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550194), [16](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549726), [38](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549944), [39](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549955), [46](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550051), [98](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550871), [99](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550876), [100](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550877). No. 8 is the text of no. 4 enciphered again with other signs.
- With none recorded, though a copy may carry one in its margin, as no. 55 does: [22](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549781), [26](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549804), [32](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549873), [40](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550229), [49](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550086), [67](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550310), [85](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550485), [107](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550800), [153](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551255), [161](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551277), [163](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551353), [242](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3552221). No. 242 has water damage and uses many code words.

## Sources searched

On 30 December 2026: Google Books for phrases and names from the three letters, and Cyphersolver's folders, pull requests and issues for legajo 1414. The printed Simancas catalogue *Papeles de Estado: Génova* summarises the volume's contents without giving texts.
