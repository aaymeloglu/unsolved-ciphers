# R. E. Enríquez to General Calles, Tapachula, 30 December 1932

A one-line typed cipher telegram. FAPECFT, Archivo Fernando Torreblanca, Fondo Plutarco Elías Calles, inv. 567 (5), fol. 555 ([scan, UNM item 8189, p. 75](https://econtent.unm.edu/digital/api/collection/fapecft/id/8189/download#page=75)). [Cyphersolver catalogue 11830](https://cyphersolver.com/solve/11830.html).

## Result

**Read in part with a key rebuilt from the same sender's telegram of April. 5 of 8 cipher words are sure (62.5%); three are probable.** Enríquez tells Calles that he leaves the next day to greet him and receive his orders.

## Reading

> ⟦Mañana [?salgo] ésa saludarlo [?y] [?recibir] sus órdenes⟧. Respetuosamente, R. E. Enríquez.

⟦ ⟧ marks the cipher and [?word] a probable word. Word division, accents and punctuation are editorial.

## Translation

> ⟦Tomorrow I [?leave] for your city to greet you [?and] [?receive] your orders⟧. Respectfully, R. E. Enríquez.

## Key

Rebuilt from the same sender's telegram of 30 April 1932, which survives in cipher (Colmex MX CM_CFCE_0020_0560_9, [PDF p. 112](https://repositorio.colmex.mx/downloads/c821gn891?locale=es#page=112)) and in clear (MX CM_CFCE_0020_2298, [PDF p. 43](https://repositorio.colmex.mx/downloads/fq977z896?locale=es#page=43), headed "DECIFRADO"). Number (15), word count (13) and time (18.15) match. The cipher sheet also has a "17." that the clear copy lacks. Enríquez signs it as constitutional governor of the state.

The two line up one for one, 35 signs to 35 letters, when CH is one sign ([pair-april.tsv](pair-april.tsv)). Every repeated sign keeps its value except U, which stands for X and for J. U is not in the December telegram.

The April key gives 37 of the 41 letters, and one more (E) with a value that does not fit. H, T and D do not occur in April. Their values come from the sense, so they are not in [key.tsv](key.tsv).

## Probable words

- *salgo*: E does not fit and H is not in the April key
- *y*: T is not in the April key
- *recibir*: D is not in the April key

## Doubtful letters

- `E` (XEXWH, 2nd) - read: E; checked: image, decode, transcription; E is D in April, and *salgo* needs S
- `H` (XEXWH, 5th) - read: H; checked: image, decode, transcription; April writes plain G as N
- `U` (BRUKL in April) - read: U; checked: image, decode, transcription; the clear copy has J

The typing is clear on both sheets. A GPT model given only the typed lines read all 41 letters of December as here, and 35 of the 36 letters of April ([its reading](verification/blind-reader.txt)). The other was K in BRUKL, read X with K as its second choice. K fits the clear copy.

## Limits

- 41 letters and one line. H, T and D occur once each, so nothing else tests their values.
- *Salgo* departs from April in two of its five letters. It rests on the April telegram, where Enríquez writes *salgo esa ... saludarlo*.
- No person has checked the reading.
- No edition or decipherment was found on 23 Dec 2026.

## Review

Gemini (read-only, through `agy`, 23 Dec 2026) checked this folder against the page images and recounted the words. The count did not change. It corrected wording only.
