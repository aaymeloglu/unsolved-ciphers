# Chicherin to Litvinov, Polish radio no. 316, 20 December 1919

A cipher cable from Georgy Chicherin, People's Commissar for Foreign Affairs, to Maxim Litvinov, the Soviet representative then negotiating in Copenhagen. It was sent by the Petrograd radio station (PTG) to Copenhagen (OXE) and taken down by Polish radio intelligence, whose sheets are in the Central Military Archive in Warsaw. The last sheet closes *stop december twentiet 1919 number 16170 tchitcherin*.

The cable went out in several parts. Each part ends with a five-figure indicator whose last three figures are the number of letters in it. Three parts are known from the Polish sheets:

| part | indicator | letters | what survives | sheets |
|---|---|---|---|---|
| a part of 675 letters | 47675 | 675 | its last 120 letters | station 16, [I.301.8.653 part 2, PDF p. 118](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=118) |
| *prodolzhenie tchetvertoe*, the fourth continuation | 47945 | 945 | 143 groups, 715 letters, with gaps | station 16, the same file, PDF pp. 118–119 |
| the last part | 47999 | 999 | 151 boxes of five, 735 letters read: the first 240 letters, one group further on and the last four letters are missing | station 9, the same file, [PDF pp. 47–48](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=47) |

Station 16's sheets are headed *oxe de ptg - nr 316 ntl w 21/12 6 la 30 russian representive litwinoff copenhaguen* and were received on 22 December at 14:30 by Corporal Lenart. They are [Cyphersolver catalogue 9483](https://cyphersolver.com/solve/9483.html), where the text is listed as unread. A typed relay of the same sheets, sent on 24 December, is in part 1 of the file (PDF pp. 32–33). Station 9's two sheets with the last part, headed *oxe de ptg*, are not in that catalogue; they were found by going through the file page by page. Station 9 also took down the beginning of the fourth continuation a second time (PDF p. 16).

## Result

**The last part is read in part, and what it says is identified. It is the close of Chicherin's appeal to the working people of the Entente countries about Poland, a text printed in *Izvestia* of 10 February 1920 and reprinted from there.** The cable, dated 20 December 1919, shows that the appeal was sent by radio to Litvinov in Copenhagen, in a somewhat different wording, two days before the Soviet peace offer to Poland of 22 December.

The cipher is a single columnar transposition of Russian written in Latin letters, 27 columns wide. The column order is the one [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/chicherin1919caw6241) recovered for Chicherin's cable to Litvinov of 17 December 1919 (their catalogue 6241). It is used here unchanged.

| last part (indicator 47999) | words | |
|---|---|---|
| **Read as the key gives them (the count)** | **36 of 152** | **23.7%** |
| With the 3 probable words (each reads only with another reader's reading of a letter) | 39 of 152 | 25.7% |
| If the abbreviations *ros.*, *pol.* and *trud.* were not allowed as words | 33 of 152 | 21.7% |

Most of the words that are not counted are not in doubt. The first 240 letters of the part were never taken down, and in a transposition those are whole columns: six of the 27 columns are lost and a seventh for half its length. Every line of the text therefore has fifteen letters in a row, and then twelve places of which five or six are filled. A word that crosses into the lost columns lacks letters and is counted as a hole, whatever the sense or the printed text says it is. Of the 116 words not counted, 3 are probable, 5 stretches have no reading (each is counted as one word, though three of them hold several), and the rest are words that lack letters, have a wrong one, or are too short to be sure of beside a gap.

The count follows `CONVENTIONS.md` section 7. A lone `x` is a separator or the full stop of an abbreviation and is not counted; *stop* is counted. A one- or two-letter word that stands next to a place not received is counted as a hole. `python3 verify.py` checks the transcription, every edit, the placing of the groups, and that the column order gives the words letter for letter, then prints the count.

The fourth continuation fits the same key, and its last fifteen lines carry the sentences of the appeal that come just before the last part. Its words are not counted: the station lost groups in ten places, and where each loss falls is settled only by which placing makes the lines read best. The 120 letters of the 675-letter part are too few to place and are not read.

## Reading

The last part. Words in [brackets] are holes: the word the sense or the printed text wants, where the letters received do not give it whole. A word marked * is probable. […] is a stretch with no reading. The paragraphs are editorial.

> … [настоятельно] [нуждается] в мире, [прав.] [Антанты] [хотят] [заставить] его [проливать] [свою] [кровь] [за] своих [худших] [врагов], [за] [представителей] [той] [царской] [реакции], [которая] в [течение] [поколений] [бесчеловечно] [угнетала] [пол.] [народ] и которая […] [если] бы снова [оказалась] [у] [власти], [стремилась] бы всеми [силами] [вновь] [поработить] [Польшу]. Стоп.
>
> [Между] [тем] [Сов.] Рос. ничем не [угрожает] [Польше] [и] готова во [всякую] [минуту] [прекратить] с [ней] военные [действия] [и] [закончить] [соглашение] [или] [длительный] мир, как об этом [было] [заявлено] [ещё] [весной] пол. [представ.] [Венцковскому]. Стоп.
>
> [Трудящиеся] [России] никому* [не] [угрожают], [признают] [самоопределение] [всех] [народностей], и [существование] [раб.]-[крест.] власти в России [есть] [единственная] [действительная] [гарантия] [ничем] [не] [нарушаемой] [независимости] [национальностей], [входивших] прежде [в] царскую* [империю]. […] [стоп] […] кругов и [тех] [народов], […] [знает] [действительное] [положение]. Стоп.
>
> [Единственная] [помеха] [наступлению] мира и [прекращению] [неисчислимых] [бедствий], [от] [которых] [страдают] труд. [массы] [России] [и] [соседних] […] [народов], [есть] [импер.] [политика] [прав.] [Антанты]. [Стоп.] [От] [вас], [трудящиеся] [Антанты], [зависит] [положить] [этому] конец*.

In English:

> … urgently needs peace, the governments of the Entente want to make it shed its blood for its worst enemies, for the representatives of that tsarist reaction which for generations inhumanly oppressed the Polish people and which … if it found itself in power again, would strive with all its strength to enslave Poland anew.
>
> Soviet Russia, meanwhile, in no way threatens Poland and is ready at any minute to stop military operations against her and to conclude an agreement or a lasting peace, as was declared as long ago as the spring to the Polish representative Więckowski.
>
> The working people of Russia threaten no one. They recognise the self-determination of all nationalities, and the existence of workers' and peasants' power in Russia is the only real guarantee of the inviolable independence of the nationalities that once belonged to the tsarist empire. … of the circles and of those peoples … knows the real situation.
>
> The only obstacle to the coming of peace and to the ending of the countless miseries from which the working masses of Russia and of the neighbouring peoples suffer is the imperialist policy of the governments of the Entente. It rests with you, working people of the Entente, to put an end to this.

The text as the key gives it, word by word, is in [`words_last.tsv`](words_last.tsv). The cable abbreviates: *prav.* for правительства, *pol.* for польский, *sov. ros.* for Советская Россия, *rab. krest.* for рабоче-крестьянской, *trud.* for трудящиеся, *imper.* for империалистическая.

## The printed appeal

*Документы внешней политики СССР*, vol. II (Moscow, 1958), no. 235, pp. 363–364, prints an "Appeal of the People's Commissariat for Foreign Affairs of the RSFSR to the working people of the countries of the Entente", signed by Chicherin, from *Izvestia* of 10 February 1920. The editors mark 10 February as the date of publication. ([Scan of the volume](https://dvp.sssr.su/II.pdf).) Its closing paragraphs run:

> … польский народ настоятельно нуждается в мире, правительства Антанты хотят заставить его проливать свою кровь за представителей той самой царской реакции, которая в течение поколений угнетала польский народ. Советская Россия, со своей стороны, ничем не угрожает Польше. Она готова во всякую минуту к прекращению с ней военных действий и к заключению с ней соглашения или длительного мира, как об этом было заявлено еще весной польскому представителю Венцковскому и как было предложено недавно радиотелеграммой непосредственно польскому правительству. Трудящиеся массы России не угрожают никакой стране, они признают право всех народностей на самоопределение. Единственная помеха наступлению мира и прекращению неисчислимых бедствий, от которых страдают трудящиеся массы России и соседних народов, а также и всей Европы, есть реакционная империалистическая политика правительства Антанты. Трудящиеся стран Согласия! От вас зависит положить конец этой политике ваших правительств.

The cable is the same appeal in another wording. Where the two differ:

- The cable does not have "and as was proposed recently by radio telegram directly to the Polish government". The radio note to Poland was sent on 22 December 1919, two days after the date of the cable.
- The cable has passages the print lacks: that the tsarist reaction would enslave Poland again if it returned to power; that workers' and peasants' power in Russia is the only real guarantee of the independence of the nationalities of the former empire; and a sentence, mostly unread, that ends "knows the real situation".
- The print adds "and of all Europe" and "reactionary", and ends "to the policy of your governments".

The print was found after the last part had been placed and its lines read as Russian, by searching the volume for the phrases the lines gave. It was then used to settle where words begin and end and what the broken words are. It was not used to place any group or to choose any letter.

## The fourth continuation

[`rows_fourth.txt`](rows_fourth.txt) gives the 945 places of this part as the key fills them, 27 to the line. In its last fifteen lines, words of the printed appeal can be made out in the order the print has them. The letters are given as they stand; `?` is a place not received.

| line | letters | the print has |
|---|---|---|
| 20 | `namda?odlinn?` | нам доподлинно |
| 22 | `?erezfr?` | французского (the cable seems to have через фр…) |
| 23 | `kot?tctvpa?i` | комитета в Париже |
| 30 | `?buiut` | требуют |
| 31 | `nnnot??erkog?` | именно теперь, когда |
| 32 | `schis??nnymi` | бесчисленными |
| 33 | `no??ietne??oinyi` | многолетней войны и |
| 34 | `zr??upolx??rodna` | разрухи польский народ настоятельно (the cable: … пол. народ на…) |

The last part begins where this one stops. The search that placed these groups knew nothing of the print.

The first twenty lines have no counterpart in the print. Single words stand out (`padenia`, нападения; `chaianny`, отчаянны…; `ap?deniuna`, нападению на; `mira`; `dipl??atii`, дипломатии; and `finx` twice, perhaps Финл., Finland), but no sentence can be followed.

## How it was read

1. **Finding the sheets.** The catalogued sheets (station 16) hold only the end of one part and a damaged fourth continuation. All 130 pages of part 1 and all 130 pages of part 2 of file I.301.8.653 were looked through for other sheets of the same cable. Part 2 has two more receptions by station 9: the last part (pp. 47–48) and a second copy of the start of the fourth continuation (p. 16). All 140 pages of I.301.8.665 part 1 were looked through as well: its December 1919 sheets (pp. 94–106) are cables of 10–13 December, and the rest is Red Army traffic of 1920–21 in figure ciphers, so nothing of 20–22 December 1919 is there. Parts 3 onward of 653 and the later parts of 665 were not looked through.
2. **Transcription.** Each set of sheets was read by three readers who saw only the images, cut into lines, and were told nothing of the key or of any reading ([`readers/`](readers/)). A letter that two of the three gave is the transcription's letter; where no two agreed it is `?`; every other reading is kept beside it. [`transcription.txt`](transcription.txt) was fixed in this form before any of it was decoded, and has not been changed since. Of its 1,772 letters, 37 are `?`. Station 16's sheets are the counted copy of the fourth continuation; the typed relay ([`readers/relay_typed.json`](readers/relay_typed.json)) and station 9's second copy were not used to change a letter.
3. **The width.** 675, 945 and 999 are all multiples of 27, so each part fills a rectangle 27 columns wide (25, 35 and 37 rows).
4. **The key.** A search for the column order of the last part alone found six short runs of neighbouring columns but no complete order. All six are in the order Cyphersolver had recovered for the cable of 17 December, also 27 columns wide. That order was then applied as it stands ([`key.json`](key.json)).
5. **Placing the groups.** The station did not take down the whole of either part, and a transposition reads only when every group stands at its true distance from the start. [`solve/layout.py`](solve/layout.py) tries where the losses fall and keeps the placing whose lines look most like Russian, by four-letter statistics. For the last part it finds three losses: the first 240 letters (the station drew one box of dots there), one group dropped without a mark on sheet 1, line 7, and the last four letters. For the fourth continuation it finds ten ([`layout.tsv`](layout.tsv)).
6. **Checks on the placing** ([`solve/`](solve/README.md)). With the letters of the same groups shuffled, or with twenty random column orders in place of the key, the best placing scores far below the real one (last part 566.5, against −70.9 at best; fourth continuation 168.5, against −44.1 at best; the 120 letters of the 675-letter part score 15.8, inside the range of their own controls, and are not read). Tried on a complete part of the 17 December cable, cut down and with one group dropped the same way, the search found the losses in four trials of five.
7. **Edits.** Four groups are taken in a reading other than the majority's ([`edits.tsv`](edits.tsv)); the words that rest on them are the three probable words and one hole. A second model, reading the boxes from the images before seeing any transcription, did not see the letters taken in three of the four (it read *vosse*, *onawe* and a four-letter *xdtm*), so those three words stay probable. In one box of the last part two of three readers saw six letters, *rvrnae*, and the text confirms six (на**р**ушаемой, **н**ациональностей, ц**а**рскую); the box of dots after it is therefore taken as four places, so that the two boxes hold ten.
8. **Print.** Searching *Документы внешней политики СССР*, vol. II, for the phrases read found the appeal (above). A web search found no source that dates the appeal to December 1919, and no reading of this cable.

Reviewed read-only by Gemini (via `agy`) on 26 December 2026: it reread 18 boxes from the images, recounted the words and checked the print. One word, *ne* beside a gap, moved from read to hole on its finding, and the count without the three abbreviations is given at its suggestion. A review by Codex was asked for and refused. The work was done on 26 December 2026.

## Files

| file | what it holds |
|---|---|
| [`transcription.txt`](transcription.txt), `FROZEN.sha256` | the transcription of all five sheets, with every reader's alternative, and its hash |
| [`readers/`](readers/) | the briefs given to the readers, their transcriptions and closing reports, the typed relay as transcribed, and the script that cut the pages into lines |
| [`key.json`](key.json) | the column order, its source, and which lines belong to which part |
| [`layout.tsv`](layout.tsv) | where letters are missing in each part |
| [`edits.tsv`](edits.tsv) | the four groups taken in another reader's reading |
| [`words_last.tsv`](words_last.tsv) | the last part word by word as the key gives it, with marks and the word wanted |
| [`rows_fourth.txt`](rows_fourth.txt) | the fourth continuation as the key gives it |
| [`solve/`](solve/README.md) | the rule that made the transcription, the search for the placing, and its checks |
| `verify.py` | checks all of the above against each other and prints the count |

The page images are not in the repository. They are in the archived scans linked above.

## Open

- **The first 240 letters of the last part and the earlier parts.** Another station's sheets of the same cable would fill the lost columns. Parts 1 and 2 of I.301.8.653 and part 1 of I.301.8.665 hold no further sheet of it; parts 3 onward of 653 and the later parts of 665 have not been looked through.
- **The fourth continuation.** Station 9's second copy (p. 16) has two groups, *iaeyt tliae*, that station 16 does not have, and station 16's sheet ends with a correction from the sender naming three groups in a row, *iujgt eeihe grsvo*. Neither has been placed. With them, and with the print as a guide for the last fifteen lines, the placing of this part could be settled and its words counted.
- **The date of the appeal.** Whether the appeal was made public in December 1919, or held back until February 1920, is not known from these sheets. The December newspapers have not been searched.
- **Doubted letters.** The three probable words and the four edits can be put to a person with `tools/sign_check.py`.
