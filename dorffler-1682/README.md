# Simon Dörffler to Charles XI of Sweden, Kraków, 6 December 1682: the page before the one already read

Riksarkivet, Stockholm, Diplomatica Polonica, SE/RA/2115/I/19/100 (R0003594), [image 303](https://sok.riksarkivet.se/bildvisning/R0003594_00303), right-hand page. 27 lines, 352 code groups. Cyphersolver catalogue 1772. The image is public domain at Riksarkivet and is linked, not kept here.

The cipher is Dörffler's numeric code. Its original key survives (Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German, CC BY 4.0) and is applied here unchanged, as [minimumnz did](https://github.com/dbourdeau/cyphersolver/tree/main/targets/dorffler1682) for the right-hand page of image 304, two pages on in the same despatch. The last group of this page (Ho-) is completed by the first group of image 304 left (-fe).

## Result

122 cipher words. 111 read as the key gives them, 6 read only after changing one digit against the ink, 5 do not read as they stand.

| | words | share |
|---|---|---|
| read, counting the six one-digit slips as read (the way the two Dörffler targets in Cyphersolver were counted) | 117 of 122 | 95.9% |
| read, counting them as holes | 111 of 122 | 91.0% |

No person has compared the digits with the image. The readers were AI sessions.

## Reading

Clear words on the page are in italics; those are loosely read and not part of the count. [Square brackets] mark what is not given by the cipher as written.

> ... [a]n seinen Or[t]h gestellet **sews** lasse. *Unterdeßen weiter* nichts **nur et** untersuche noch verlange, als daß E. K. Mt. von der Sachen Bewantnus **fl** hier in Pohlen allemahl klaren und grundlichen Unterricht haben mögen.
>
> *Allso kan* hierbey auch nicht verhalten, welcher Gestalt mir nicht wenig Nachdenckens giebet, daß *Mr Zierowsky die* Tractirung einer Alliance mit Pohlen so secrete **gehestall**, *da aber Hr* E. K. Mt. Plenipo[t]entiarius am Kayserlichen Hofe, Herr Graf Oxenstiern, mich berichtet, *eben damahls als* der Brandenburgsche Envoye Monsieur Krakau zu Wien gewesen, *die* Kayserliche Ministri fre[y] und of[fe]ntlich debitirt gehabt, daß eine triple Alliance zwischen dem Kayser, E. K. Mt. und Pohlen geschlossen und so **gitt** als klar und richtig ware. *Also durch der* Frantzösche Ministe[r] Sebbeuille allarmirt und bewogen [w]orden, seine Apprehension gegen den Herrn Grafen mercken zu lassen.
>
> *Eben diese Maniere* zu agiren mercke ich auch bey diesem Ho[fe] ...

The five words in bold are the holes. From the sense, `sews` should be *seyn*, `gitt` *gut*, and `gehestall` a verb such as *gehalten*; none of these is one digit from what the readers saw, so they are left open.

## Translation

... let it rest in its place. Meanwhile I neither look into nor ask for anything further (?) than that Your Royal Majesty may always have clear and thorough information on how the matter stands here in Poland.

So I cannot keep back here that it gives me no little to think about that Mr Zierowsky [keeps] the negotiation of an alliance with Poland so secret, whereas Your Royal Majesty's plenipotentiary at the Imperial court, Count Oxenstierna, reports to me that just when the Brandenburg envoy Monsieur Krockow was in Vienna, the Imperial ministers gave it out freely and openly that a triple alliance between the Emperor, Your Royal Majesty and Poland had been concluded and was as good as clear and settled. By this the French minister Sébeville was alarmed and moved to let the Count see his apprehension.

I notice this same way of acting at this court too ...

The men: Johann Christoph Zierowsky, Imperial resident in Poland; Gabriel Oxenstierna, Swedish envoy at Vienna; Lorenz Georg von Krockow, Brandenburg envoy at Vienna (the cipher spells Kra-ka-u); the marquis de Sébeville, French envoy at Vienna. These identifications are mine, from the offices named in the text.

## How it was read

1. Two AI sessions each transcribed the whole page from the image alone, with no key and no other file. They agreed on 332 of 352 groups. A third read the 15 lines where they differed.
2. The rule was fixed before decoding: the first reading of a group is the one most readers gave first, and every other reading any reader gave is kept after a slash. That text was frozen: `transcription.txt`, SHA-256 `0db5df31312b4eb20e38278a38bb9c20d4f967fdfdf4c50240731eb129c74875`.
3. `key.tsv` was applied. Where the first reading gave no word and a reader's other reading did, that one was taken (8 places, `edits.tsv`, kind `alt`).
4. The crop the first three readers had was cut at the binding. A fourth session read the line starts and twelve lines again on a wider crop, still without key or decode. It found a first digit at the fold on two lines (kind `later`: 231 *eine*, 215 *und*).
5. Six groups give the word only with one digit changed against what all readers saw (kind `slip`). In four of them the Stockholm clerk's interlinear decipherment on the page has the expected word (Plenipotenti..., frey, offentlich, Minister).

`python3 dorffler-1682/verify.py` checks the hash, every edit, that `words.txt` is exactly what the key gives, and the counts in `counts.json`.

## Files

`transcription.txt` frozen text; `blind/A.txt` to `D.txt` the readers' files, with their readings of the clerk's line; `blind/consensus.py` the majority rule; `key.tsv` the key (Mike German's transcription); `edits.tsv`; `words.txt`; `decryption.txt`; `counts.json`; `verify.py`.

## Open

- The five holes, and the six slips, need a person's eye on the image. `tools/sign_check.py` can build the check page.
- The left-hand pages of images 303 and 304 belong to the same despatch. Their line ends run into the binding.
- Image 302 has more cipher from the earlier part of the despatch and was not read. Where the despatch begins was not established.
