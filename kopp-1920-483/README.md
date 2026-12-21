# Kopp to Chicherin, radiogram 483, Berlin, 13 November 1920

A Soviet diplomatic radiogram from Viktor Kopp, the Soviet representative in Berlin, to Georgy Chicherin, People's Commissar for Foreign Affairs in Moscow. It was intercepted by Polish radio intelligence and copied by hand onto a *Radjotelegram* form. The form is received 15 November, station 2707.

Source: Central Military Archive, Warsaw (CAW-WBH), Division II of the Polish General Staff, I.301.8.660, part 7, PDF p. 40, folio 880 ([archived scan](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=40)). [Cyphersolver catalogue 6905](https://cyphersolver.com/solve/6905.html).

The German service heading reads *berlin nr 110 w 121 15/11 - volkskommissar des auswärtigen tschitscherin moskau - funkspruch nummer 483 vom 13 november 1920 salambo*. The body opens with the spelled-out words *tschetyre piat mil stop*. It closes with the indicator **44500**. Its last three figures, 500, are the number of cipher letters received, once the operator's three repeated groups are set aside. In other SALAMBO radiograms they are not always the length (no. 534 gives 191 for 166 letters).

## Result

**Read in part. The key is recovered from the ciphertext alone, and the sense of most of the message is clear. 28 of 71 cipher words read as the key gives them (39.4%).** The text is Russian in Latin letters in a single columnar transposition of 25 columns, with its own column order. No reading of this message was found in print or online.

| | words | |
|---|---|---|
| **As the transcription stands, no reader's second reading used (the count)** | **28 of 71** | **39.4%** |
| With the 11 probable words (each reads with one blind reader's second reading of a letter) | 39 of 71 | 54.9% |
| Without the three borderline words below | 25 of 71 | 35.2% |

The count follows `CONVENTIONS.md` section 7, the same rule Cyphersolver uses. A lone `x` between words is a word separator and is not counted, as in Cyphersolver's reading of the sibling radiogram 534. *Stop* is counted. `python3 verify.py` checks the transcription's hash, every edit, and that the column order gives the words letter for letter, then prints the count.

Borderline words, counted as read:

- *де* and *Польж*: the French communist's name, not identified.
- *комунистка*: spelled with one m, as is *комунистов* later in the message. The spelling is not attested in the sibling radiograms.

The 32 holes are words the sense makes clear, but with a letter the key does not give as written. Most are the same few look-alike pairs in the Polish clerk's hand:

- c for e (*ehieherinu* for Чичерину, *arcstovana*, *ce* for её);
- a or o swapped (*uslaviiah*, *stap*, *peredona*);
- n for m, and h for k or l.

Whether the error is the clerk's, the radio operator's or ours cannot be told from this single copy.

## Reading

Words in [brackets] are holes: the word the sense wants where the letters do not give it as written. A ? marks a conjecture. The text runs continuously; the line breaks below are editorial.

> [Склянскому?] от Шипека. [Немцам?] [передана] [стенографическая] [записка] [доклада] тов. [Ленина], [сделанного] [им] в ЦИК [...] [относительно] какого-то американского договора в Сибири. Стоп.
>
> Тов. [Чичерину] от [Шипека]. [Французская] комунистка де Польж [арестована] в Варшаве, где находится в [ужаснейших] [условиях]. [Стоп.] [Её] [видел] один член [чехословацкой] компартии. Стоп.
>
> Верховный совет [поручил] [контрольной] комиссии Антанты, находящейся в Берлине, вести [усиленное] наблюдение за [деятельностью] русских [комунистов], [находящихся] [в] [Германии], и [сообщить?] о них [точные] [сведения].

## Translation

> [To Sklyansky?] from Shipek. [The Germans have been given?] a [stenographic] [record] of the [report] of Comrade [Lenin], [made] by [him] in the Central Executive Committee, [...] about some American agreement in Siberia. Stop.
>
> To Comrade [Chicherin] from [Shipek]. A [French] communist, de Polge, [has been arrested] in Warsaw, where she is held in [terrible] [conditions]. [Stop.] [She was seen] by a member of the [Czechoslovak] Communist Party. Stop.
>
> The Supreme Council has [instructed] the Entente [Control] Commission in Berlin to keep [close] watch on the [activity] of Russian [communists] [in] [Germany] and [to report?] [exact] [information] about them.

Notes on the reading:

- **The opening.** The first word, *skhianskam?*, is read here as *Sklyansky* only on its shape. Efraim Sklyansky was deputy chairman of the Revolutionary Military Council. Two letters stand between ЦИК and *otnositelqmo*, *ak*, and they make no word as written. The word before *peredana* is written *nemxrn*. *Немцам*, "to the Germans", is a guess from the sense.
- **The American agreement in Siberia.** This is probably the Kamchatka concession then being negotiated with the American Washington Vanderlip, which Lenin defended in public speeches in late 1920. That identification is a conjecture. Which report of Lenin's is meant has not been identified.
- **Names.** *Shipek* (written *shipcka* and *skipekr*) and *de Polge* have not been identified.
- **The Supreme Council** is presumably the Allied Supreme Council. The commission is the Inter-Allied Control Commission in Berlin.
- **Spelling.** *щ* is written *sc* (*nahodiasceisia*, *soibscatg*), as in Cyphersolver's sibling readings (*soobscitq*). *ю* is written *w* (*nablwdenie*), as in no. 534.

## How it was read

1. **Check that it is open.** On 21 Dec 2026, `tools/check_open.py --id 6905` (against Cyphersolver `origin/main` 85e5d6c43) and a search of their open and recent pull requests and issues found no target, claim or reading of no. 483. The open series pull request [#2928](https://github.com/dbourdeau/cyphersolver/pull/2928) covers nos. 436, 480, 560, 590, 642, 643, 667, 249 and 796 and Bronski 160, not 483. Catalogue 9212, a Kopp radiogram fragment received the same day, is a different and longer text (it starts *atlnj laotm* and ends 38949). The facing folio 881 holds no. 484 and an English press message, with no decipherment of 483.
2. **Two blind readers, then a third.** Two readers given only strips cut from the scan transcribed lines 4-22 independently: A was a Claude Opus session and B a Claude Sonnet session. They knew nothing of the key, the language or any reading. Their only calibration was the clear German heading and the English message on folio 881. They agreed on 85.5% of letters and gave the same 103 groups. Most disagreements were one shape read k by one reader and h by the other (19 times), and a group-final stroke read v or o (15 times). Reader C, a fresh Claude Opus session, read all the lines again with the same material. It was first asked to learn k, h, o, v, a, r, c, e, m and n from the clear heading. C reported that its lines 9-14 had less care than the rest.
3. **The transcription.** `solve/consolidate.py` applies a rule written before reader C's file arrived. The letter two or three readers give is the text, and with no majority it is `?`. Every other reading is kept as an alternative. Hashed in `FROZEN.sha256`.
4. **Edits before decoding** (`edits.tsv`).
   - The operator wrote three groups twice: *kxkin* across a line end, and the pair *vaurh catca*. The second copies are dropped.
   - All three readers give the last group of line 13 as four letters (*nvoi*); it is padded with `?` at the end.
   - Two readers give the first group of line 21 as six letters (*sdevri*), and reader B gives five (*sdevi*). Reader A noted that the stroke read r may belong to the dotted i. B's reading is taken, as an alternative. One word, *комиссии*, rests on it and is counted as probable.
   - With these edits the body has exactly the indicator's 500 letters.
5. **Search.** Cyphersolver's transposition fitter, unchanged (`solve/README.md`), was run over widths 15 to 32. Width 25 scores 0.628 and the next best width 0.082. At width 25 the best of 40 shuffled copies scores 0.074. On radiogram 551, whose key Cyphersolver already holds, the same search returned the published order exactly. The order was first found on an earlier, single transcription made before any key was known; this transcription gives the same order.
6. **Words.** The output was cut into words (`words.tsv`). A word counts only if the key gives it letter for letter from the transcription. Twelve more alternatives were then taken from the blind readers, chosen group by group so that none changes a word counted as read. Each word that rests on one is probable. Three wanted words could not be completed that way and stay holes.
7. **Print and web.** Neither the full text of *Документы внешней политики СССР*, vol. III (1959), nor *Советско-германские отношения*, vol. II (1971), on djvu.online has this telegram. Both were searched for Копп, ноября 1920, Вандерлип, стенограм, француженк, коммунистк, Шипек and контрольн. Their Kopp documents of November 1920 are other texts. Google Books searches in Russian, German and English for the message's phrases returned nothing relevant. The British HW 12 decrypts and the Moscow files were not available.

## Files

| | |
|---|---|
| `readers/` | The three blind passes as returned, the briefs the readers were given, the A/B comparison and the line layout used to cut the strips. Paths in them are shortened to the reader's own folder. The strips themselves are not committed (the scan is the archive's). |
| `transcription.txt`, `FROZEN.sha256` | The transcription and its hash |
| `edits.tsv` | Every departure from the transcription's first reading |
| `key.json` | The 25-column order and the length |
| `words.tsv` | The key's output cut into words, with marks and the Russian reading |
| `verify.py` | Checks all of the above and prints the count |
| `solve/` | The consolidation rule and the search results |

## Open

- A person's look at the places the readers disputed, especially k/h and o/v. Most probable words and many holes turn on one of them.
- A second reception of no. 483, if one survives in parts 5-6 of I.301.8.660. The sibling no. 534 has two.
- Shipek, de Polge, and the Lenin report.
