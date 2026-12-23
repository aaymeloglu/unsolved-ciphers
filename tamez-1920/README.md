# E. Tamez to General Calles, Nogales, April [1920]

A partly ciphered telegram in faint pencil. Colegio de México, Archivo Plutarco Elías Calles, MX CM_CFCE_0020_2821, PDF pp. 2-6, cipher on pp. 5-6 ([scan](https://repositorio.colmex.mx/downloads/44558h98g?locale=es#page=5)). [Cyphersolver catalogue 11472](https://cyphersolver.com/solve/11472.html), where the sender is given as Gámez.

## Result

**Read in part with a surviving key. 18 of 22 cipher words are sure (81.8%); four are probable.** Only the source is in cipher: the head of the Intelligence Department in Nogales gave Tamez the news and asked not to be named. The clear text on pp. 2-4 warns Calles that federal troops are being sent against General Ángel Flores and are to land at Guaymas and Topolobampo.

## Reading

> en la inteligencia de que ella me fue proporcionada por ⟦el jefe del dep. de [?inteligencia] de este lugar⟧, quien se presentó hoy á esta oficina manifestando verdadero interés en que estas noticias les fuera comunicada á Ud. ⟦Este [?señor] me rogó que no se [?dijera] que él daba esta [?información]⟧. Salúdolo afect. E. Tamez

⟦ ⟧ marks the cipher and [?word] a probable word. Accents, capitals and punctuation are editorial.

## Translation

> on the understanding that it was given to me by ⟦the head of the [?intelligence] dep[artment] of this place⟧, who came to this office today showing real interest in having this news passed on to you. ⟦This [?gentleman] asked me that it not be [?said] that he was giving this [?information]⟧. Affectionate greetings, E. Tamez

## Key

One letter for one letter, from a typed sheet in the same archive headed "CLAVE", with the note "Sr. E. Tamez con el Sr. Gral Calles. Exclusiva" (MX CM_CFCE_0020_1065, [PDF p. 36](https://repositorio.colmex.mx/downloads/ng451n37g?locale=es#page=36), leaf 105). It is applied unchanged ([key.tsv](key.tsv)). `verify.py` repeats the decryption and the count.

## Sender and date

- The sender is E. **Tamez**, not Gámez. The signature reads Tamez, and a key book in the same archive ([MX CM_CFCE_0020_1064](https://repositorio.colmex.mx/concern/archival_documents/tb09j971b?locale=es), PDF p. 9) lists "C. Emiliano Tamez, Insp. del Serv. de Migración, NOGALES, SON."
- The year is not on the form. The troops sent against Flores fit April 1920, as the entry says. The archive dates the file holding the key to 1923-1924.

## Doubtful letters

J and Y have the same shape inside a word in this hand, and the key gives them different values (N and C). Where a word needs one of them, the sense chose it.

- `Q` (QJTPUK, 1st) - read: Q; checked: image, decode, blind shape check; Q gives J, so the word comes out as *jnteligencia*
- `J` and `Y` (QJTPUK ZPJYKE) - read: J, J, Y; checked: image, decode; same shape
- `W` and `V` (WPJVF, 1st and 4th) - read: W, V; checked: image, decode, blind shape check
- `J` (WPJVF, 3rd) - read: J; checked: image, decode; same shape as Y
- `S` (SP, 1st) - read: S; checked: image, decode, blind shape check; D would give *be*
- `Q` (CKQPFE, 3rd) - read: Q; checked: image, decode; called illegible in the blind shape check; G is possible
- `S` (KJMVFSEYKVJ, 6th) - read: S; checked: image, decode; called illegible in the blind shape check; O is possible
- `J` (KJMVFSEYKVJ, last) - read: J; checked: image, decode; the blind shape check says G

## Blind shape check (23 Dec 2026)

Andrew Aymeloglu matched eleven boxed letters to shapes cut from the same telegram. The [rule](verification/sign-check-RULE.md), written the same day before any answer, took every sign where two AI transcriptions disagreed, plus one odd final letter, and three controls. Its [hashes](verification/sign-check-commitment.txt) were recorded locally before the answers and were not published. He had already seen the proposed Spanish, but the sheet did not say which sign each question showed.

- All three controls passed. Of the eight targets, four came back as transcribed, two were illegible, one was a different shape and one is not counted.
- The one not counted offered J and Y as separate options. He pointed out that they are the same letter shape, which led to the note above.
- That leaves seven targets, under the eight that Cyphersolver asks for, so it is not recorded there as a sign check.
- Sure words before the check: 17 of 22. After: 18, because *me* is now sure. *Señor* stays probable because of its J.

Files: `verification/sign-check-*`. The sheet and the page renders the build script needs are not included, as they are copies of the archive's scan.

## Limits

- A GPT model given only the enhanced lines, with no key, read none of the cipher words exactly as here ([its reading](verification/blind-reader.txt)). It mixes up u and n, c and e, and p and r. The transcription was therefore settled with the key at hand, and is not independently confirmed.
- Gemini, asked to read the enhanced lines before it opened the transcription, had CPH, CP and GOP as here, and *gijtpuk* and *zpjyjke* among its choices for QJTPUK and ZPJYKE. It could not read most of p. 6.
- The catalogue's own first reading, made without this key, has *qjytpuk, zpjykes, puutp uozef* for QJTPUK, ZPJYKE, PWTP, UOZEF.
- The faint clear text on pp. 2-4 is summarised, not transcribed.
- No edition or decipherment was found on 23 Dec 2026.

## Review

Gemini (read-only, through `agy`, 23 Dec 2026) checked this folder against the page images and recounted the words. The count did not change. It corrected wording only.
