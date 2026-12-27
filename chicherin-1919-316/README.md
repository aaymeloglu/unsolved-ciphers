# Chicherin to Litvinov, Polish radio no. 316, 20 December 1919

A cipher cable from Georgy Chicherin, People's Commissar for Foreign Affairs, to Maxim Litvinov, the Soviet representative then negotiating in Copenhagen. It was sent by the Petrograd radio station (PTG) to Copenhagen (OXE) and taken down by Polish radio intelligence, whose sheets are in the Central Military Archive in Warsaw. The last sheet closes *stop december twentiet 1919 number 16170 tchitcherin*.

The cable went out in several parts. Each part ends with a five-figure indicator whose last three figures are the number of letters in it. Three parts are known from the Polish sheets:

| part | indicator | letters | what survives | sheets |
|---|---|---|---|---|
| a part of 675 letters | 47675 | 675 | its last 120 letters | station 16, [I.301.8.653 part 2, PDF p. 118](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=118) |
| *prodolzhenie tchetvertoe*, the fourth continuation | 47945 | 945 | 143 groups: 141 of the text (705 letters) and two taken as false starts by the sender. 48 groups of the text were not taken down; station 9 has two of them | station 16, the same file, PDF pp. 118–119; station 9, [PDF p. 16](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=16) |
| the last part | 47999 | 999 | 151 boxes of five, 735 letters read: the first 240 letters, one group further on and the last four letters are missing | station 9, the same file, [PDF pp. 47–48](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=47) |

Station 16's sheets are headed *oxe de ptg - nr 316 ntl w 21/12 6 la 30 russian representive litwinoff copenhaguen* and were received on 22 December at 14:30 by Corporal Lenart. They are [Cyphersolver catalogue 9483](https://cyphersolver.com/solve/9483.html), where the text is listed as unread. A typed relay of the same sheets, sent on 24 December, is in part 1 of the file (PDF pp. 32–33). Station 9's two sheets with the last part, headed *oxe de ptg*, are not in that catalogue; they were found by going through the file page by page. Station 9 also took down three stretches of the fourth continuation a second time, on a sheet headed *oxe de ptg - rd rp - tchetvertoe* (PDF p. 16): its first sixteen groups, five from the middle, and a stretch of sixteen further on (fifteen boxes, one of them dots), the first two of which station 16 missed.

## Result

**The fourth continuation and the last part are read in part, and what they say is identified. They are the later part of Chicherin's appeal to the working people of the Entente countries about Poland, a text printed in *Izvestia* of 10 February 1920 and reprinted from there.** The cable, dated 20 December 1919, shows that the appeal was sent by radio to Litvinov in Copenhagen two days before the Soviet peace offer to Poland of 22 December, and in a different wording. It has a passage on Finland that the print lacks, and it says that the Entente is pushing Poland into an offensive on Moscow in conjunction with Denikin, "whom the Entente wants to save at any price".

The cipher is a single columnar transposition of Russian written in Latin letters, 27 columns wide. The column order is the one [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/chicherin1919caw6241) recovered for Chicherin's cable to Litvinov of 17 December 1919 (their catalogue 6241). It is used here unchanged.

| words read as the key gives them | | |
|---|---|---|
| fourth continuation (indicator 47945) | 19 of 163 | 11.7% |
| last part (indicator 47999) | 36 of 152 | 23.7% |
| **Both parts (the count)** | **55 of 315** | **17.5%** |
| With the 4 probable words (three read only with another reader's reading of a letter, one only with a letter from station 9's copy) | 59 of 315 | 18.7% |
| If the abbreviations *fin.*, *dipl.*, *pol.*, *ros.* and *trud.* were not allowed as words | 47 of 315 | 14.9% |

Most of the words that are not counted are not in doubt. Both stations missed long stretches, and in a transposition a stretch missed is a set of whole columns, so every line of the text is broken in the same places. A word that crosses a lost column lacks letters and is counted as a hole, whatever the sense or the printed text says it is.

In the fourth continuation station 16 missed 48 of the 189 groups: two near the start, sixteen in the middle and the last thirty. Six of the 27 columns are lost whole and five more in part; station 9's copy gives ten letters of two of them. Station 16's letters never stand more than six in a row, so only short words stand whole, though the sense runs without a break from the first line to the last. Of the 715 letters in place, 660 are the letter the reading wants. Of the 144 words not counted, 1 is probable, 121 lack letters, 6 are complete but have a wrong letter, 2 are the letters *pra i*, which may be *pra* and *i* or *prav* with a wrong letter, and 14 are words of one or two letters beside a gap. *Nastoiatelno*, which begins in this part and ends in the next, is counted once, in the last part.

In the last part the first 240 letters were never taken down: six of the 27 columns are lost and a seventh for half its length. Every line has fifteen letters in a row, and then twelve places of which five or six are filled. Of the 116 words not counted, 3 are probable, 5 stretches have no reading (each is counted as one word, though three of them hold several), and the rest are words that lack letters, have a wrong one, or are too short to be sure of beside a gap.

The count follows `CONVENTIONS.md` section 7. A lone `x` is a separator or the full stop of an abbreviation and is not counted; *stop* is counted. A one- or two-letter word that stands next to a place not received is counted as a hole. A word of which no letter was received is left out of the count (one in the fourth continuation, three in the last part). `python3 verify.py` checks the transcription, every edit, the placing of the groups, and that the column order gives the words letter for letter, then prints the count.

The 120 letters of the 675-letter part are too few to place and are not read.

## Reading

Words in [brackets] are holes: the word the sense or the printed text wants, where the letters received do not give it whole. A word marked * is probable. […] is a stretch with no reading. The paragraphs are editorial.

The fourth continuation:

> [И] вот* [теперь], [когда] [Антанте] [потребовалось] [направить] [новый] удар [на] [нас], в [Финляндии] [начался] [новый] [взрыв] [агитации] [милитаристов]. [Её] [правые] [партии] [опять] [заволновались], [требуя] [участия] [в] [нападении] [на] нас. [Формируются] [и] [скапливаются] у [наших] [границ] [добр.] [отряды]. [И] [нам] [известно] [о] тех [отчаянных] [усилиях], [которые] [принимает] [антантовская] [дипломатия], и [угрожая] [Финляндии], и [увещевая] [её], [чтобы] [толкнуть] [её] к [нападению] [на] [нас] [вопреки] [самым] [очевидным] [элементарнейшим] [интересам] фин. [народа] и [вопреки] [нашему] [миролюбию] [и] [неизменно] [дружелюбному] [отношению] [к] [независимому] фин. [народу]. Стоп.
>
> [Главным] [же] [предметом] [этих] [усилий] [антан.] [дипломатии] [стал] [польский] [народ]. И нам [доподлинно] [известно] [о] [попытках], [которые] [производит] [антан.] дипл. [через] [франц.] [пра] [и] [через] пол. [комитет] в [Париже], [чтобы] [именно] [теперь] [толкнуть] [Польшу] [к] [наступлению] [на] [Москву] [в] [связи] [с] [Деникиным], [которого] [во] [что] [бы] [то] [ни] [стало] [Антанта] [хочет] [спасти]. [Стоп.]
>
> [Именно] [теперь], [когда] [пол.] [раб.] [орг.] [всех] [направлений], [все] [до] [единой], [громко] [требуют] [мира] [с] [Сов.] [Рос.], [именно] [теперь], [когда] [измученный] [бесчисленными] [бедствиями] [многолетней] [войны] и [нынешней] [разрухи] пол. [народ] …

The last part, which follows without a break:

> … [настоятельно] [нуждается] в мире, [прав.] [Антанты] [хотят] [заставить] его [проливать] [свою] [кровь] [за] своих [худших] [врагов], [за] [представителей] [той] [царской] [реакции], [которая] в [течение] [поколений] [бесчеловечно] [угнетала] [пол.] [народ] и которая […] [если] бы снова [оказалась] [у] [власти], [стремилась] бы всеми [силами] [вновь] [поработить] [Польшу]. Стоп.
>
> [Между] [тем] [Сов.] Рос. ничем не [угрожает] [Польше] [и] готова во [всякую] [минуту] [прекратить] с [ней] военные [действия] [и] [закончить] [соглашение] [или] [длительный] мир, как об этом [было] [заявлено] [ещё] [весной] пол. [представ.] [Венцковскому]. Стоп.
>
> [Трудящиеся] [России] никому* [не] [угрожают], [признают] [самоопределение] [всех] [народностей], и [существование] [раб.]-[крест.] власти в России [есть] [единственная] [действительная] [гарантия] [ничем] [не] [нарушаемой] [независимости] [национальностей], [входивших] прежде [в] царскую* [империю]. […] [стоп] […] кругов и [тех] [народов], […] [знает] [действительное] [положение]. Стоп.
>
> [Единственная] [помеха] [наступлению] мира и [прекращению] [неисчислимых] [бедствий], [от] [которых] [страдают] труд. [массы] [России] [и] [соседних] […] [народов], [есть] [импер.] [политика] [прав.] [Антанты]. [Стоп.] [От] [вас], [трудящиеся] [Антанты], [зависит] [положить] [этому] конец*.

In English:

> And now, when the Entente has needed to aim a new blow at us, a new outburst of militarist agitation has begun in Finland. Its right-wing parties are astir again, demanding a share in the attack on us. Volunteer detachments are being formed and massed at our borders. And we know of the desperate efforts that Entente diplomacy is making, both threatening Finland and exhorting her, to push her into an attack on us, against the plainest and most elementary interests of the Finnish people and against our love of peace and our unchangingly friendly attitude to the independent Finnish people.
>
> But the chief object of these efforts of Entente diplomacy has become the Polish people. And we know for certain of the attempts that Entente diplomacy is making, through the French government and through the Polish committee in Paris, to push Poland at this very moment into an offensive on Moscow in conjunction with Denikin, whom the Entente wants to save at any price.
>
> At this very moment, when the Polish workers' organisations of every tendency, every one of them, are loudly demanding peace with Soviet Russia, at this very moment, when the Polish people, worn out by the countless miseries of a war of many years and of the present ruin,
>
> urgently needs peace, the governments of the Entente want to make it shed its blood for its worst enemies, for the representatives of that tsarist reaction which for generations inhumanly oppressed the Polish people and which … if it found itself in power again, would strive with all its strength to enslave Poland anew.
>
> Soviet Russia, meanwhile, in no way threatens Poland and is ready at any minute to stop military operations against her and to conclude an agreement or a lasting peace, as was declared as long ago as the spring to the Polish representative Więckowski.
>
> The working people of Russia threaten no one. They recognise the self-determination of all nationalities, and the existence of workers' and peasants' power in Russia is the only real guarantee of the inviolable independence of the nationalities that once belonged to the tsarist empire. … of the circles and of those peoples … knows the real situation.
>
> The only obstacle to the coming of peace and to the ending of the countless miseries from which the working masses of Russia and of the neighbouring peoples suffer is the imperialist policy of the governments of the Entente. It rests with you, working people of the Entente, to put an end to this.

The text as the key gives it, word by word, is in [`words_fourth.tsv`](words_fourth.tsv) and [`words_last.tsv`](words_last.tsv). The cable abbreviates: *prav.* for правительства, *pol.* for польский, *sov. ros.* for Советская Россия, *rab. krest.* for рабоче-крестьянской, *rab. org.* for рабочие организации, *trud.* for трудящиеся, *imper.* for империалистическая, *fin.* for финский, *antan. dipl.* for антантовская дипломатия, *franc.* for французское, *dobr.* for добровольческие. In the fourth continuation the letters *pra i* stand where the print has правительства и: either *pra* is правительство cut short with no stop after it, or the word is *prav* and the *i* is a wrong letter. Both are counted as holes. For "offensive" the letters received are *?vs?upleni?*, which наступлению fits with one letter wrong and ко вступлению with none. One lone *x* stands after толкнуть, where no stop is wanted.

## The printed appeal

*Документы внешней политики СССР*, vol. II (Moscow, 1958), no. 235, pp. 363–364, prints an "Appeal of the People's Commissariat for Foreign Affairs of the RSFSR to the working people of the countries of the Entente", signed by Chicherin, from *Izvestia* of 10 February 1920. The editors mark 10 February as the date of publication. ([Scan of the volume](https://dvp.sssr.su/II.pdf).) From the passage on Poland to the end it runs:

> … Нам доподлинно известно об энергичных усилиях французского правительства и польского комитета в Париже, имеющих целью бросить Польшу на Советскую Россию и принудить ее идти на помощь Деникину. Именно теперь, когда польские рабочие организации всех направлений громко требуют мира с Советской Россией, именно теперь, когда измученный бесчисленными бедствиями многолетней войны и разрухи польский народ настоятельно нуждается в мире, правительства Антанты хотят заставить его проливать свою кровь за представителей той самой царской реакции, которая в течение поколений угнетала польский народ. Советская Россия, со своей стороны, ничем не угрожает Польше. Она готова во всякую минуту к прекращению с ней военных действий и к заключению с ней соглашения или длительного мира, как об этом было заявлено еще весной польскому представителю Венцковскому и как было предложено недавно радиотелеграммой непосредственно польскому правительству. Трудящиеся массы России не угрожают никакой стране, они признают право всех народностей на самоопределение. Единственная помеха наступлению мира и прекращению неисчислимых бедствий, от которых страдают трудящиеся массы России и соседних народов, а также и всей Европы, есть реакционная империалистическая политика правительства Антанты. Трудящиеся стран Согласия! От вас зависит положить конец этой политике ваших правительств.

The cable is the same appeal in another wording. Where the two differ:

- The cable has a passage on Finland before the passage on Poland: militarist agitation, right-wing parties demanding a share in the attack, volunteer detachments massing at the border, and the Entente threatening and exhorting Finland. The print says nothing of Finland.
- The cable calls the Polish people "the chief object" of the Entente's efforts, and says the aim is to push Poland "at this very moment" into an offensive on Moscow in conjunction with Denikin, "whom the Entente wants to save at any price". The print has "to throw Poland against Soviet Russia and to force her to go to Denikin's aid", and earlier in the same text it says that the counter-revolution of Yudenich, Denikin and Kolchak has been crushed.
- The cable has "every one of them" after the workers' organisations and "the present ruin" for the print's "ruin".
- The cable does not have "and as was proposed recently by radio telegram directly to the Polish government". The radio note to Poland was sent on 22 December 1919, two days after the date of the cable.
- The cable has passages the print lacks: that the tsarist reaction would enslave Poland again if it returned to power; that workers' and peasants' power in Russia is the only real guarantee of the independence of the nationalities of the former empire; and a sentence, mostly unread, that ends "knows the real situation".
- The print adds "and of all Europe" and "reactionary", and ends "to the policy of your governments".

The print was found after the last part had been placed and its lines read as Russian, by searching the volume for the phrases the lines gave. In the last part it was then used to settle where words begin and end and what the broken words are, and not to place any group or to choose any letter. In the fourth continuation it was also used to place groups, as the next section says.

## The placing of the fourth continuation

Station 16 wrote its 143 groups in one run, with no mark where it missed any. The part is 189 groups long, and each of the 27 columns is 35 letters, seven groups, so every group stands in one column and a group missed moves each later group five lines on.

| on the sheets | in the text |
|---|---|
| the first 20 groups, *vvvyv* to *snspg* | in place from the start |
| between *snspg* and *guaor* (sheet 1, line 8) | 2 groups missed |
| the next 68 groups, *guaor* to *vctpv* | in place |
| between *vctpv* and *bfmnl* (sheet 2, line 4) | 16 groups missed; the last two are station 9's *iaeyt tliae* |
| *nejie* (sheet 2, line 7) and *oafok* (sheet 2, line 13) | not part of the text. Each is taken as a false start by the sender, sent again as the group after it, *sjiei* and *oafxy*; neither carries a mark on the sheet |
| after *ssdah*, the last group on the sheet | 30 groups missed |

This placing was not found by the search in [`solve/layout.py`](solve/layout.py). The search put ten losses, and under them only some columns of the last fifteen lines read. Those lines were then set against the print, which gives the letters a column must have there. That showed *iinix vctpv* and *ssdah* out of place, and where they belong. Because the station's groups stand in the order sent, those few fix the others: there is room for four groups, not five, between *mmbns* and *ssdah*, and the four groups before *iinix* exactly fill the top of its column. The first twenty lines, which have no counterpart in the print, then read as they stand. They are the check on the placing, since the print could not have supplied them.

What supports it ([`solve/fourth.txt`](solve/fourth.txt), by the four-letter measure the search uses):

- **The lines.** All 35 read as Russian. Under the search's placing they score 222.5; under this one 394.3, and 414.2 with station 9's two groups. The search, run again on the 141 groups without *nejie* and *oafok*, puts the last loss where it is here, splits the middle one in two (three groups before *vctpv*, thirteen after it), puts the first ten groups late, and scores 312.5. In the search's own controls the same letters shuffled score −178.8 to −124.5 ([`solve/layout_fourth.tsv`](solve/layout_fourth.tsv)).
- **The two groups left out.** Leaving out any of the other 48 groups from *bfmnl* to *mmbns* in place of *nejie* costs 17.5 or more. With *sjiei* in its place the column gives the *s* of *nashemu* (нашему), the *j* of *drujelubnomu* (дружелюбному) and the *e* of *je* (же). Between *oafok* and *oafxy* the measure hardly chooses (5.2); the text does, since *pravye* (правые) needs the *y*. Neither gives the *v* that *vzryv* (взрыв) wants in the fourth place, and that word is a hole.
- **Station 9's two groups.** At the place given they add 19.8. At every other place in the gap they lose, and 200 shuffles of their ten letters gain 16.2 at most. *iaeyt* stands at the foot of a column station 16 missed and supplies the *i* of *mira* (мира), the *a* of *kogda* (когда), the *e* of *bedstviami* (бедствиями), the *y* of *nyneshnei* (нынешней) and the *t* of *nastoiatelno* (настоятельно).
- **Station 9's other letters.** Its copy played no part in the placing. The two stations both have a letter in 157 places and differ in 15. In 10 of the 15 the text wants station 9's letter, in 2 station 16's and in 3 neither: so *k* for *h* in *hacgn* (Москву), *r* for *s* in *smeoh* (громко), *r* for *a* in *vntav* (вопреки). They are not used in the count.

After *ssdah* station 16's sheet has a full stop, then a line in clear, *ttere rl group after iujgt eeihe grsvo*, then the sender's sign-off, *pse qsl* and the call signs. The clear line is taken as a correction from the sender ("there, one group after *iujgt*"). Whether the sender broke off after *ssdah* or the station lost the last thirty groups and picked up again at the correction, the sheet does not show. None of the three groups is on the sheets. Tried at each of the 40 places in the gaps, they gain 5.8 at best, no more than shuffled letters do, and in no missed group does the text want more than two of a group's five letters. The correction is taken to belong to a part of the cable that these sheets do not hold.

## How it was read

1. **Finding the sheets.** The catalogued sheets (station 16) hold only the end of one part and a damaged fourth continuation. All 130 pages of part 1 and all 130 pages of part 2 of file I.301.8.653 were looked through for other sheets of the same cable. Part 2 has two more receptions by station 9: the last part (pp. 47–48) and a second copy of the start of the fourth continuation (p. 16). All 140 pages of I.301.8.665 part 1 were looked through as well: its December 1919 sheets (pp. 94–106) are cables of 10–13 December, and the rest is Red Army traffic of 1920–21 in figure ciphers, so nothing of 20–22 December 1919 is there. Parts 3 onward of 653 and the later parts of 665 were not looked through.
2. **Transcription.** Each set of sheets was read by three readers who saw only the images, cut into lines, and were told nothing of the key or of any reading ([`readers/`](readers/)). A letter that two of the three gave is the transcription's letter; where no two agreed it is `?`; every other reading is kept beside it. [`transcription.txt`](transcription.txt) was fixed in this form before any of it was decoded, and has not been changed since. Of its 1,772 letters, 37 are `?`. Station 16's sheets are the counted copy of the fourth continuation; the typed relay ([`readers/relay_typed.json`](readers/relay_typed.json)) and station 9's second copy were not used to change a letter.
3. **The width.** 675, 945 and 999 are all multiples of 27, so each part fills a rectangle 27 columns wide (25, 35 and 37 rows).
4. **The key.** A search for the column order of the last part alone found six short runs of neighbouring columns but no complete order. All six are in the order Cyphersolver had recovered for the cable of 17 December, also 27 columns wide. That order was then applied as it stands ([`key.json`](key.json)).
5. **Placing the groups.** The station did not take down the whole of either part, and a transposition reads only when every group stands at its true distance from the start. [`solve/layout.py`](solve/layout.py) tries where the losses fall and keeps the placing whose lines look most like Russian, by four-letter statistics. For the last part it finds three losses: the first 240 letters (the station drew one box of dots there), one group dropped without a mark on sheet 1, line 7, and the last four letters ([`layout.tsv`](layout.tsv)). The fourth continuation is placed as the section above says.
6. **Checks on the placing** ([`solve/`](solve/README.md)). With the letters of the same groups shuffled, or with twenty random column orders in place of the key, the best placing scores far below the real one (last part 566.5, against −70.9 at best; fourth continuation, under the search's own placing, 168.5, against −44.1 at best; the 120 letters of the 675-letter part score 15.8, inside the range of their own controls, and are not read). Tried on a complete part of the 17 December cable, cut down and with one group dropped the same way, the search found the losses in four trials of five.
7. **Edits.** In the last part four groups are taken in a reading other than the majority's ([`edits.tsv`](edits.tsv)); the words that rest on them are three probable words and one hole. In the fourth continuation two groups are left out as false starts by the sender, and no letter is changed. Its probable word, *вот*, takes its last letter from station 9's copy ([`second.tsv`](second.tsv)). A second model, reading the boxes from the images before seeing any transcription, did not see the letters taken in three of the four (it read *vosse*, *onawe* and a four-letter *xdtm*), so those three words stay probable. In one box of the last part two of three readers saw six letters, *rvrnae*, and the text confirms six (на**р**ушаемой, **н**ациональностей, ц**а**рскую); the box of dots after it is therefore taken as four places, so that the two boxes hold ten.
8. **Print.** Searching *Документы внешней политики СССР*, vol. II, for the phrases read found the appeal (above). A web search found no source that dates the appeal to December 1919, and no reading of this cable.

Reviewed read-only by Gemini (via `agy`) on 26 December 2026, twice. On the last part it reread 18 boxes from the images, recounted the words and checked the print; one word, *ne* beside a gap, moved from read to hole on its finding, and the count without the abbreviations is given at its suggestion. On the fourth continuation it first read two lines of station 16's sheet and one of station 9's from the images and wrote its own Russian for the first thirteen lines of the key's output, which agrees with the reading here; it then checked the words, the count, the placing and the print. On its findings the *i* after *pra* moved from read to hole, *nastoiatelno* is counted once, the leaving out of *nejie* and *oafok* is stated as an inference, and six figures or phrases in this file were corrected. A review by Codex of the last part was asked for and refused. The work was done on 26 December 2026.

## Files

| file | what it holds |
|---|---|
| [`transcription.txt`](transcription.txt), `FROZEN.sha256` | the transcription of all five sheets, with every reader's alternative, and its hash |
| [`readers/`](readers/) | the briefs given to the readers, their transcriptions and closing reports, the typed relay as transcribed, and the script that cut the pages into lines |
| [`key.json`](key.json) | the column order, its source, and which lines belong to which part |
| [`layout.tsv`](layout.tsv) | where letters are missing in each part |
| [`edits.tsv`](edits.tsv) | the four groups taken in another reader's reading, and the two left out |
| [`second.tsv`](second.tsv) | the two groups of the fourth continuation that only station 9 took down, and where they stand |
| [`words_fourth.tsv`](words_fourth.tsv), [`words_last.tsv`](words_last.tsv) | each part word by word as the key gives it, with marks and the word wanted |
| [`rows_fourth.txt`](rows_fourth.txt) | the fourth continuation as the key gives it, 27 letters to the line |
| [`solve/`](solve/README.md) | the rule that made the transcription, the search for the placing, and its checks |
| `verify.py` | checks all of the above against each other and prints the count |

The page images are not in the repository. They are in the archived scans linked above.

## Open

- **The lost columns and the earlier parts.** Another station's sheets of the same cable would fill the columns lost in both parts, and would show where the sender's correction belongs. Parts 1 and 2 of I.301.8.653 and part 1 of I.301.8.665 hold no further sheet of it; parts 3 onward of 653 and the later parts of 665 have not been looked through.
- **The date of the appeal.** Whether the appeal was made public in December 1919, or held back until February 1920, is not known from these sheets. The December newspapers have not been searched.
- **Doubted letters.** The three probable words of the last part and its four edits can be put to a person with `tools/sign_check.py`.
