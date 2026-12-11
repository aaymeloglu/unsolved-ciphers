# Simon Dörffler to Charles XI of Sweden, Kraków, 6 December 1682: the page before the one already read

Riksarkivet, Stockholm, Diplomatica Polonica, SE/RA/2115/I/19/100 (R0003594), [image 303](https://sok.riksarkivet.se/bildvisning/R0003594_00303), right-hand page. 27 lines, 352 code groups. Cyphersolver catalogue 1772. The image is public domain at Riksarkivet and is linked, not kept here.

The cipher is Dörffler's numeric code. Its original key survives (Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German, CC BY 4.0) and is applied here unchanged, as [minimumnz did](https://github.com/dbourdeau/cyphersolver/tree/main/targets/dorffler1682) for the right-hand page of image 304, two pages on in the same despatch. The last group of this page (Ho-) is completed by the first group of image 304 left (-fe).

## Result

Verified: 116 of 122 cipher words (95.1%). 109 read as the key gives them, 7 read only after changing one digit against the ink, 6 do not read as they stand. The Stockholm clerk's decipherment stands between the lines of the page, so the text was not unknown: what is new here is the transcription, the count, and the places where the cipher as written departs from his.

| | words | share |
|---|---|---|
| read, counting the seven one-digit slips as read | 116 of 122 | 95.1% |
| read with no digit changed | 109 of 122 | 89.3% |

Cyphersolver counts a one-digit slip against a surviving key as read, and entered the page at 116 of 122 ([review, 9 Dec 2026](https://github.com/dbourdeau/cyphersolver/pull/1561#issuecomment-7554927442)). Its reviewers compared the reading with the Stockholm clerk's decipherment between the lines of the page and found that it agrees. The clerk has *seyn*, *und* and *weit* at three of the six holes.

The transcription is by AI sessions. Andrew Aymeloglu read 15 doubted places from crops with no candidate readings (`human.tsv`, 9 Dec 2026); the rest of the 352 groups no person has compared with the image.

## Reading

Clear words on the page are in italics; those are loosely read and not part of the count. [Square brackets] mark what is not given by the cipher as written.

> ... [a]n seinen O[r]th gestellet **sews** lasse. *Unterdeßen weiter* nichts **nur et** untersuche noch verlange, als daß E. K. Mt. von der Sachen Bewantnus **fl** hier in Pohlen allemahl klaren und grundlichen Unterricht haben mögen.
>
> *Allso kan* hierbey auch nicht verhalten, welcher Gestalt mir nicht wenig Nachdenckens giebet, daß *Mr Zierowsky die* Tractirung einer Alliance mit Pohlen so secrete **gehestall**, *da aber Hr* E. K. Mt. Pleni[po]tentiarius am Kayserlichen Hofe, Herr Graf Oxenstiern, mich berichtet, *eben damahls als* der Brandenburgsche Envoye Monsieur Krakau zu Wien gewesen, *die* Kayserliche Ministri fre[y] und of[fe]ntlich debitirt gehabt, daß eine triple Alliance zwischen dem Kayser, E. K. Mt. **b** Pohlen geschlossen und so **gitt** als klar und richtig ware. *Also durch der* Frantzösche Ministe[r] Sebbeuille allarmirt und bewogen [w]orden, seine Apprehension gegen den Herrn Grafen mercken zu lassen.
>
> *Eben diese Maniere* zu agiren mercke ich auch bey diesem Ho[fe] ...

The six words in bold are the holes. The clerk's line has *seyn* for `sews`, *undt* for `b` (215) and, as Cyphersolver's reviewers read it, *weit* for `gitt`. From the sense `gehestall` should be a verb such as *gehalten*. None of these is one digit from the ink, so they stay holes.

## Translation

... let it rest in its place. Meanwhile I neither look into nor ask for anything further (?) than that Your Royal Majesty may always have clear and thorough information on how the matter stands here in Poland.

So I cannot keep back here that it gives me no little to think about that Mr Zierowsky [keeps] the negotiation of an alliance with Poland so secret, whereas Your Royal Majesty's plenipotentiary at the Imperial court, Count Oxenstierna, reports to me that just when the Brandenburg envoy Monsieur Krockow was in Vienna, the Imperial ministers gave it out freely and openly that a triple alliance between the Emperor, Your Royal Majesty and Poland had been concluded and was as good as clear and settled (the clerk: *so weit als klar und richtig*). By this the French minister Sébeville was alarmed and moved to let the Count see his apprehension.

I notice this same way of acting at this court too ...

The men: Johann Christoph Zierowsky, Imperial resident in Poland; Gabriel Oxenstierna, Swedish envoy at Vienna; Lorenz Georg von Krockow, Brandenburg envoy at Vienna (the cipher spells Kra-ka-u); the marquis de Sébeville, French envoy at Vienna. The names are identified from the offices given in the text.

## How it was read

1. Two AI sessions each transcribed the whole page from the image alone, with no key and no other file. They agreed on 332 of 352 groups. A third read the 15 lines where they differed.
2. The rule was fixed before decoding: the first reading of a group is the one most readers gave first, and every other reading any reader gave is kept after a slash. That text was frozen: `transcription.txt`, SHA-256 `0db5df31312b4eb20e38278a38bb9c20d4f967fdfdf4c50240731eb129c74875`.
3. `key.tsv` was applied. Where a reader's other reading gave the word the sentence needs and the first reading did not, that one was taken. Two first readings were words that do not fit (192 *mit*, 340 *Strasburg*), and at R12 the reading taken (102) was no reader's first choice (8 places, `edits.tsv`, kind `alt`).
4. The crop the first three readers had was cut at the binding. A fourth session read the line starts and twelve lines again on a wider crop, still without key or decode. It saw a pale first digit at the fold on R19 (kind `later`: 231 *eine*) and offered 215 as a second choice for the first group of R20.
5. Seven groups give the word only with one digit changed against what all readers saw (kind `slip`). In five of them the Stockholm clerk's interlinear decipherment on the page has the expected word (an, Plenipotenti..., frey, offentlich, Minister).

6. A person then read 15 places from crops (`tools/sign_check.py`). He read 96 and 346 where the decode takes them (*Kra-ka-u*, *Wien*), and read `87.92.59.131.26` and `88.34.60` as frozen, so `gehestall` and `gitt` are what the ink has. At three slips he read the frozen digits (34, 63, 34): the slip is on the page, not in the transcription. He read 45 at the start of R20, so 215 *und* is not taken and that word is a hole. He could not see a digit before the 3 at the start of R19, so 231 *eine* rests on reader D alone. At R02 he read 63.59 (as reader D did) where the frozen text has 62.59; neither gives a word.

`uv run python dorffler-1682/verify.py` checks the hash, every edit, that `words.txt` is exactly what the key gives, and the counts in `counts.json`.

Not checked: the four men in the translation note (Zierowsky, Oxenstierna, Krockow, Sébeville) are identified from the offices the text names, from general knowledge, and were not looked up in a reference work.

## Files

`transcription.txt` frozen text; `blind/A.txt` to `D.txt` the readers' files, with their readings of the clerk's line; `blind/consensus.py` the majority rule; `key.tsv` the key (Mike German's transcription); `edits.tsv`; `words.txt`; `decryption.txt`; `counts.json`; `places.tsv` and `human.tsv` the person's check; `verify.py`.

## Open

- The six words that do not read. Andrew Aymeloglu read two of them (`gehestall`, `gitt`) from the image as transcribed, so the fault there is the writer's or the key's. At the other four he read a digit differently or could not read one, and none of his readings gives a word.
- The left-hand pages of images 303 and 304 belong to the same despatch. Their line ends run into the binding.
- Image 302 has more cipher from the earlier part of the despatch and was not read. Where the despatch begins was not established.
