# Intercepted royalist letters, May 1646 (BL Add MS 72438 ff. 9-10)

**Status, 31 Dec 2026:** the letter of 13 May (f. 10) is read. Paolo Rosson published the first connected reading on 4 Oct 2026 ([reading, key and notes](https://github.com/pangoleen/cipher-readings/tree/main/oxford-1646)), from the transcription in this folder: 652 of 735 signs without a doubt mark, 43 with one, 20 not read and 20 illegible. warrofua read it with Claude for Cyphersolver on 25 Dec 2026 ([issue #4005](https://github.com/dbourdeau/cyphersolver/issues/4005), [reading](https://github.com/dbourdeau/cyphersolver/blob/main/targets/charlesi1646nicholas/reading.md)): 280 of its 399 cipher words by Cyphersolver's count. It is Sir Edward Nicholas writing to Charles I from besieged Oxford. The letter of 21 May (f. 9) is not read. The work in this folder, of 16 Sept 2026, recognised that f. 10 is in the cipher of the King's letters to Nicholas printed in Evelyn, and fixed about 45 values.

**Item:** two intercepted letters in cipher among the papers of Georg Rudolph Weckherlin, secretary for foreign tongues to Parliament: f. 10, 13 May 1646, "May it please your Majesty", signed in cipher, to Charles I; and f. 9, 21 May 1646, "My Lord". Listed as unsolved on Satoshi Tomokiyo's Cryptiana page. DECODE records 8624 and 8623, status "Non-decrypted". Images were obtained through the DECODE project with permission and are not redistributed; `f10_ct.txt` and `f9_ct.txt` are our own transcriptions from them.

## What the volume contains

Add MS 72438 is Weckherlin's collection of cipher keys and intercepted correspondence, 81 DECODE records. Two pages explain most of it:

- **f. 25** is a contemporary index headed "Cyphers taken in the Lord Digby's cabinet" (Sherburn, October 1645), numbering the captured keys 80 to 139. Each key page in the volume carries its index number in the margin: f. 27 is no. 84 (Bennet), f. 52 no. 113 (Digby and Vavasour), f. 70 no. 125 ("Mr Browne's cypher", the big 700-entry key of the Paris resident Richard Browne), f. 78 no. 130 (Col. Hurleston, a syllabary), f. 82 no. 132 (Sir Kenelm Digby), and so on.
- **f. 77** carries no. 129, which the index describes as "without name, from the Queen's Court". Only one page survives: names 559 to 580 (Marquis of Newcastle, Lord Digby, Daniel O'Neale, Davenant 562, the Dutch ambassadors Boreel, Renswoude and Joachimi, the Brederodes, Mme Dona, Mlle Coignet, Mme Vantelet, "Mylord" 572, "Madame" 573, Prince Maurice, Exeter, Scarborough, Jersey, Guernsey). Every other record in the volume was checked; the rest of key 129 is not there.

## The cipher of f. 10

The King's letters to Sir Edward Nicholas of 24 June and 16 August 1646, printed with Nicholas's interlinear decipherments in Evelyn, *Diary and Correspondence* (1857) vol. 4 pp. 178-179, use the same values: and 112, be 121, I 209, if 213, left 234, me 250, my 251, nor 269, not 270, of 280, or 281, send 341, to 360, with 409, where 412, which 413, write 422, you 429, Earl 503, Marquis 550, Hertford 520. All of these fit f. 10, where the context adds "your Majesty" (430 543, five times). The 1857 OCR is unreliable for the numbers (it prints 122 for 422 and drops values), so the archive.org page scans were read directly.

It is not key no. 129 of Digby's cabinet. In that key 562 is Davenant and 572 "Mylord"; in f. 10 they are Oxford and Parliament: "to render Oxford to him for the use of ye Parliament", where *render* and *Parliament* are placed by the sense and *of ye* is in clear. Decoding `f10_ct.txt` with Cyphersolver's table on 26 Dec 2026 gives continuous English that joins the words written in clear, and 555 in the signature as Nicholas.

The letter was written a fortnight after the King left Oxford. Fairfax has finished his bridge at Marston and offers honourable terms, and Oxford has had no word from the King since he left. Parliament's Commons Journal for 25 May 1646 records Fairfax's packet of "several intercepted Letters in Characters" being sent to Sir Walter Erle to decipher; on 30 May Erle reported one of them (Nicholas to Ashburnham, 15 May). The Journals print no decipherment of the 13 May letter.

## The word list

Rosson found that the word list is that of the King's cipher with Captain Titus of 1648, printed with its decipherments in George Hillier, *Narrative of the Attempted Escapes of Charles the First* (1852), pp. 153-161. The numbers of 1646 are those of 1648 with a small shift for each group of initial letters. Rosson's key has 261 codes.

## Structure

- 0 to 99: letter homophones, roughly three or four per letter. Fixed from Evelyn: s 56, i 40 and 63, r 17 and 18, e 67 and 69, w 78, o 31, d 81, c 90, b 27, n 7.
- 100 to about 430: a word list grouped by initial letter but not strictly alphabetical within a letter (with 409, where 412, which 413).
- From 431: names, places and things, then figures from 643. 449 is glossed "I.H." by Nicholas; the signature is 555 697 496, Nicholas and two nulls.
- 370 is the ending *-tion*: "d i r e c 370" occurs twice, i.e. "direction". The King's cipher also uses two-letter symbols ("or", "at", "if", "he"), none visible in f. 10.

`key.txt` holds the values fixed here; `apply_key.py key.txt f10_ct.txt` renders the partial reading they give. `key129.txt` holds the names on f. 77.

## What failed

`solve.py` anneals the 218 spelled-letter tokens (61 symbols, 12 fixed) against a character 5-gram model built from Bruce's *Charles I in 1646*, Evelyn vol. 4 and the Nicholas Papers (since 18 Sept 2026 fetched by `cipherkit.corpora` en; `uv run python solve.py key.txt f10_ct.txt 4 1`). Output is vowel soup. **The matched control says this negative is uninformative:** `solve.py --control`, a synthetic text with the same letter-run lengths and 61 symbols enciphered from the corpus, reads at 0.07 to 0.12 token-weighted key recovery on three seeds. The solver cannot read anything of this shape. What read the letter was the printed values and the clear words between the numbers, not statistics: the spelled runs are mostly suffixes ("596 d", "585 s") and two- or three-letter fragments between word codes, and the word codes (413 tokens, 173 distinct) are a word-substitution problem with no constraint beyond the initial letter.

Also negative: every other key in the volume against f. 10 (Browne no. 125, the Bennet, Digby, Hurleston, Nicholas-circle and French keys); Bruce 1856, which prints the King's 1646 letters to the Queen from deciphered copies with no cipher numbers.

## What would finish it

For f. 10, a sign-by-sign comparison of the two readings, and a second letter in the same cipher or a contemporary decipherment to confirm the values that occur only once. Places to look: Add MS 72438 f. 11 (not a DECODE record, so probably plaintext, possibly Weckherlin's decipher of f. 10); Bodleian Tanner MSS 59-60 (intercepted letters of 1646); TNA SP 16/514. The British Library's digitised-manuscripts viewer has been offline since the 2023 cyber attack.

## f. 9

Not attacked beyond noting that it uses a different, smaller key (max value 343) in which 226 reads "London" by the key recovered from the deciphered f. 4 intercept of 1645. Rosson tried the key of f. 10 and the Titus key on it and got no words.

## Sources

- DECODE database (de-crypt.org), records 8623, 8624, 8627, 8694, 8701 and the rest of BL Add MS 72438.
- Evelyn, *Diary and Correspondence*, ed. Bray (1857), vol. 4, pp. 178-179; archive.org item diarycorresponde41evel, leaves 186-187.
- Bruce (ed.), *Charles I in 1646: Letters of King Charles the First to Queen Henrietta Maria*, Camden Society 1856.
- Journal of the House of Commons vol. 4, 25 and 30 May 1646 (British History Online).
- Satoshi Tomokiyo, [Unsolved Historical Ciphers](https://cryptiana.web.fc2.com/code/unsolved.htm).
