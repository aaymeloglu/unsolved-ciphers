# Catalogue sweep: undeciphered ciphers outside the standard lists

Compiled 18 September 2026 from three catalogues that Tomokiyo's, Schmeh's and Dunin's lists draw
on thinly: the DECODE database, the Biblioteca Nacional de España, and PARES (Simancas, the Archivo
Histórico Nacional, the Nobleza archive, the Corona de Aragón). **Status checked against
Cyphersolver's `origin/main` on 26 December 2026.** The catalogue records themselves are the
September pulls; DECODE, the BNE and PARES were not queried again. Entries were selected from
catalogue records and public metadata, not from the leaves.

Status goes out of date within days. Before starting anything here, refresh it and run
`tools/check_open.py`:

    git -C ../cyphersolver fetch origin main
    uv run python catalogue/upstream_status.py ../cyphersolver > catalogue/upstream-status.tsv

then rerun the three `rank_*.py` scripts (the command is at the top of each).

Scripts and data in [`catalogue/`](catalogue/): `fetch_decode.py` (1,187 record pages), `fetch_pares.py`
`fetch_pares_pages.py` and `fetch_pares_images.py` (1,115 units, 536 description pages and image viewers), the BNE pull inside `rank_bne.py`'s
docstring, `upstream_status.py` (what Cyphersolver holds for each record, in
[upstream-status.tsv](catalogue/upstream-status.tsv)), and the three `rank_*.py` scripts that produce
[decode-ranked.md](catalogue/decode-ranked.md), [bne-ranked.md](catalogue/bne-ranked.md) and
[pares-ranked.md](catalogue/pares-ranked.md). The JSONL files are the raw pulls. `exclude.txt` and
`pares-exclude.txt` hold what was already on Tomokiyo's list or in Cyphersolver in September.

Classes, by what stands between us and a reading:

- **A**: a key is attached to the record or sits in the same archive under a known shelfmark, and the
  images are public. The work is transcription and lookup, as with Ottobon and Starhemberg.
- **B**: a key or a decipherment of a sibling exists somewhere identifiable, but the images need a
  login, a reproduction order, or a visit.
- **C**: described as ciphered, no key known, no images online. A finding aid for later.

## 1. DECODE: 1,187 records marked non-decrypted or partly decrypted in September

Most of this list is no longer open:

| Records | State on 26 December 2026 |
|---|---|
| 25 | On Tomokiyo's list or in Cyphersolver before the sweep |
| 866 | Worked at Cyphersolver since: read, read in part, found in print, found to hold no cipher, or tried without a reading |
| 51 | Not worked at Cyphersolver, though 30 are listed there; DECODE itself has a deciphered text attached |
| 78 | Listed at Cyphersolver as a catalogue entry or lead, not yet worked there |
| 167 | None of these |

The match is by DECODE record number, so a letter Cyphersolver files under its shelfmark alone can
still show as unheld (R8345, our Moray letter, does). DECODE's status field is unreliable in the same
way: many records it calls non-decrypted have been in print since the nineteenth century.

### What the September leads came to

| Records | What | Status, 26 December 2026 |
|---|---|---|
| R3811–R3815, R4625, R4645, R4734, R4736 | Kurtz von Senftenau to Trauttmansdorff, 1638–39 (Plzeň) | All nine read in part, Cyphersolver `kurtz1639` |
| R5019–R5024, R5029 | Charles VI to Windischgrätz, 1720–22, and a family letter of 1721 (Plzeň) | The six records are four letters, three read and one in part (`windischgraetz1720`, `windischgraetz1720b`); R5029 in part, 64% (`windischgraetz1721`) |
| R2785, R2786 | Louis XIII, by Brulart de Sillery, to Brulart de Léon, 1615 and 1617 (BnF) | Deciphered between the lines at the time; transcribed in `brulart1615` |
| R413 | Boswell, 1628 (SP 106/5) | Read by Mark Woodard in 2021; Ralph Boswell to his cousin William, not the 1643 cipher (`boswell1628`) |
| R8347, R8348 | Moray regency, 1569 (BL Add MS 33531) | Both had contemporary decipherments (`hamilton1569`, `throck1569`); neither key fits our Moray letter |
| R8465, R8473, R8533, R8559, R8573 | Lee and Ghinucci to Wolsey, 1526–27 | Mostly clear text. The cipher runs were deciphered at the time and are read with Tomokiyo's key (`lee1526`), R8533 in part |
| R660 | Valaresso, 1624 (SP 106/10) | Read here, [`venetian-cifer-1624/`](venetian-cifer-1624/) |
| R931 | English royalist letter, September 1645 (SP 106/10) | **Open**: six published keys tried at Cyphersolver, none fits (`sp106r931`) |
| R595 | Cipher sheet from Eichel, 1758 | Carries no message: nulls (`eichel1758`) |
| R1212 | Bornemisza to Ferdinand I, c. 1556 (Vienna) | Read, with the key on the leaf before it (`r1212`) |
| R1325 | Vienna Staatskanzlei, 4 pp | Not worked. Cyphersolver notes it as a French despatch of 1764, not 1600 |
| R10171 | Queen María to Alfonso V, 1435 (ACA) | **Open**: the 1437 key R10183 does not fit, and 42 signs are too few to solve alone (`maria1435`) |
| R10172–R10179 | Ferdinand the Catholic to Escrivà, 1495–98 (ACA Sástago 193) | The series was edited by Parisi, *Pedralbes* 24 (2004), with its key; Cyphersolver confirmed R10176 in it. Check each letter there first |
| R10180 | The same to Garcilaso de la Vega, 1498 | Claimed: a proposed reading was filed on 26 December 2026 (Cyphersolver issue 4217) |

### Collections still holding unworked records

Counts are records with nothing at Cyphersolver beyond, at most, a listing.

| Records | Collection | Note |
|---|---|---|
| 72 | Real Academia de la Historia, signaturas 9/23–9/34 | Catholic Monarchs to Charles V, Spanish, images behind the login. Cyphersolver has read letters of Sánchez, Lope Hurtado, Soria and Sessa from the same volumes, so several keys of 1522–24 are in hand. |
| 61 | Vatican, Barb. lat. 6956 | Well worked by others; 53 of the 61 are already listed at Cyphersolver. |
| 14 | Vatican Archive, Segreteria di Stato, Spagna 6/I–II and Francia 7 | Alessandrino, 1569: keys and transcriptions attached. Cyphersolver found contemporary decipherments for the neighbouring letters (`alessandrino1568`), so expect the same here. |
| 10 | Vienna, Staatskanzlei | About 200 keys of the fonds in DECODE; no correspondent named on most. |

The Brussels (inv. 2559), Naples (Esteri 2337), Stockholm and most of the Hague records listed here in
September have since been worked at Cyphersolver.

## 2. Biblioteca Nacional de España: 173 manuscript records mentioning cipher

Pulled through the catalogue's public Primo API with the manuscripts facet. After dropping music
tablature: 58 letters described as ciphered with no decipherment in the note (8 of them since worked at
Cyphersolver, 50 not), 41 with the plaintext
noted alongside (interlinear, overwritten, or a "traducción de la cifra" on following leaves), and 2
keys or treatises. Full table in [bne-ranked.md](catalogue/bne-ranked.md). BDH digitisation is not
in the catalogue record and must be checked by shelfmark; the Ottobon volume (Mss/994) was, so the
BNE does put such material online.

### Worth confirming first

| Date | Shelfmark | What | Why, and status on 26 December 2026 |
|---|---|---|---|
| 12 May 1548; 1548–1554 | RES/261/73; MSS/20212/29, MSS/7909/189–192, MSS/20210/15, MSS/20214/61, MSS/7913/127 | Diego Hurtado de Mendoza (ambassador at Rome) to Cardinal Granvelle, one letter "cifrada" and a bundle of six with the first ciphered; Cardinal Carpi to Granvelle, six letters partly ciphered (1548–1550); Cardinal Sigüenza (1554); Jean de Saint-Mauris (1548, French) | The Granvelle correspondence at the BNE (MSS/7900s) is a coherent run of 1544–1555 diplomatic cipher. Van Durme's *Correspondance* and the Besançon Granvelle papers hold keys of exactly this circle. **Hurtado de Mendoza 1548 is read in part and Sigüenza 1554 read at Cyphersolver** (`mendoza1548`, `siguenza1554`); the Rome letter RES/261/73 and Saint-Mauris are listed leads there. Carpi is not listed by shelfmark. |
| 1622 | MSS/1868/96, RES/227/122, MSS/1869/17 | Archduke Leopold to Fernández de Córdoba, one letter "cifrada" without the overwritten decipherment its siblings have; Marqués de Mirabel to Carlos Coloma, Lyon, 8 Dec 1622, "carta cifrada"; the "papel cifrado" on the Palatinate war | Thirteen siblings in the same series carry the decipherment written over the cipher, which is a key in all but name. **Mirabel to Coloma is read in part at Cyphersolver** (`coloma1622`, 82%). MSS/1868/96 is not listed there; two cipher papers in MSS/1869 are, as entry 11979. |
| 1628–1629 | MSS/1870/127–151 | Fernández de Córdoba to Philip IV and Olivares from Alessandria and Milan, seven letters "cifrada" or "mayormente cifrada", copies "para enviar a Don Fernando" | Same circle as 1622. **Not worked**; two items of July 1628 in the volume are entry 11980 at Cyphersolver. Class A if the volume is digitised. |
| 1658; 1664 | MSS/18621/14, 15, 27, 39 | Philip IV to the Marqués de Caracena, two royal letters ciphered, two partly | Habsburg royal cipher of the 1650s; PARES lists ciphered royal letters to Caracena and Albornoz 1648–1651 in AHNOB Osuna and Frías, so keys or decipherments exist across the two holdings. **Not worked** under these shelfmarks. Class B. |
| 1679–1681 | MSS/18632/43–44, RES/261/58, MSS/20210/46 | Leopold I to Charles II, three letters "texto en español y cifrado", one autograph of 14 April 1680 (Prague); Diego Crolope, 12 Jan 1681, "texto cifrado" | Vienna–Madrid family cipher; the ÖStA Chiffrenschlüssel in DECODE cover the 1670s. **The letter of 14 April 1680 is read in part at Cyphersolver** (`leopold1680`); MSS/18632 and Crolope are not worked. |
| 1470–1479 | MSS/20211/56, 98, 123 (the three unread) | Thirteen letters of Ferdinand the Catholic to his father Juan II; ten have "cifra interlineal" (read), three are only "parcialmente cifrada": Dueñas 12 Nov 1470, Bilbao 5 Aug 1476, Córdoba 4 Nov 1478 | The ten read siblings give the key. Volume MSS/20211 is on BNE Digital. **Not worked**; the Córdoba letter is lead 1598 at Cyphersolver, and two letters of 1473 from the volume are done there (`ferdinand1473`). |
| 1508–1512 | MSS/18640/54/1–8 | Ferdinand to Jerónimo de Vich, five letters, each with "traducción de la cifra" on its last leaves | Not targets: read. But they are the key for AHN Estado 8715, read at Cyphersolver; see section 4 for the fourth. |
| 1612; 18th c.; c. 1861 | MSS.MICRO/12253, MSS/18657/20, Gayangos (not expanded) | Tamayo de Vargas, *Cifra, contracifra, antigua y moderna* (485 ff.); *Reglas para descifrar sin contracifra*; Gayangos, *Alfabetos y cifras* from the Puebla correspondence 1488–1498 | Keys and method, not targets. The Gayangos volume is the key set for the Puebla–Ferdinand letters, of which PARES lists "carta en cifra" units at Simancas PTR 54 (1505). |

## 3. PARES: 1,115 units described as ciphered, 536 before 1800

Text searches for *carta cifrada*, *en cifra*, *cifrada(s)*, *descifrada* and *carta en cifra* across the
whole portal, then every pre-1800 description page. 70 units are transcriptions, decipherments or
drafts by their title or summary; 34 have been worked at Cyphersolver; 432 remain, though a bundle of
several letters stays in that count even when some of its letters have been read. Full table with each unit's summary in
[pares-ranked.md](catalogue/pares-ranked.md).

**396 of the 432 have images on PARES, 5,031 page images in all.** The results list flags only three
as "Digitalizado Completamente", but each unit's image viewer reports its page count, and every
Simancas Estado unit has one (the 36 without are mostly Nobleza bundles and the Corona de Aragón
Sástago letters, whose viewer says no images are attached). So the Spanish material is class A or B
on images, and what stands between us and a reading is the key: Simancas keeps the Estado ciphers
as a separate series, and a key found for one Genoa letter of 1581 reads the forty-four beside it.
The archivist's title says "cifrada" and no more; a decipherment may sit in the same legajo
unmentioned, and in the Santa Cruz papers the summaries say so explicitly: several of Philip IV's
ciphered letters to the Marqués de Santa Cruz (1632–1635) are marked *[Sin descifrar]* and one *posible
descifrado*. Those have since been read, in whole or part, at Cyphersolver.

### Series

| Units in September | Years | Series | Note, and status on 26 December 2026 |
|---|---|---|---|
| 50 + 45 + 39 + 35 + 25 + 16 + 14 + 14 + 11 × 4 | 1553–1600 | AGS Estado, Génova legajos 1383–1430 | The Genoa embassy: Gómez Suárez de Figueroa, Pedro de Mendoza, Pedro González de Mendoza, Juan Andrea Doria, Sfondrato, to Philip II and Philip III. Dozens of letters per year "cifrada" with their duplicates, every one with images on PARES. Simancas holds the Estado keys; DECODE has 12 AGS records, none of these. The largest homogeneous body of undeciphered-as-catalogued cipher in the sweep. **Barely touched, and keys now exist**: the Imperial cipher of 1544–54 (Cyphersolver `eraso1552`), the embassy syllabary of 1577 (`idiaquez1577`), Cp.30 (`genova1580`, 382 of 389 words) and Cg.12 for 1582–85 (`sfondrato1582`, `genova1418`). |
| 16 | 1520–1521 | AGS PTR 1–3 | Cardinal of Tortosa (Adrian of Utrecht) and the Comuneros war; most units are transcriptions, i.e. the decipherments exist beside the ciphers. Class C for the ciphers, but a key can be rebuilt from the pairs. One letter of September 1520 is read in part at Cyphersolver (`adrian1520`). |
| 22 + 20 + 11 | 1520–1674 | AHNOB Santa Cruz, Osuna, Frías | Philip IV's ciphered letters to the Marqués de Santa Cruz (1632–1635, three bundles marked *[Sin descifrar]* in the summary, 21 of 22 units with images), to Cardinal Albornoz and Oñate at Rome (1648), Infantado (1650), Caracena (1651), Frías (1664) | Same royal ciphers as the BNE Caracena letters; the Santa Cruz units are the ones the archive itself calls unread. **Largely done at Cyphersolver**: `santacruz1624`, `santacruz1630`, `santacruz1632` (81%), `santacruz1634` (94%), `santacruz1635` (96%). |
| 13 + 14 | 1639–1643 | AGS Estado 3594–3598 | Milan and Venice embassies under Philip IV. The Genoa letters in these legajos are partly worked at Cyphersolver (`genes1638`, `genes1643`, `philip1638`). |
| 6 | 1495–1497 | ACA Diversos, Sástago 193 | Ferdinand the Catholic to his ambassador Juan Ram, "carta del Rey en cifra"; the same letters are DECODE R10172–R10180 (section 1, class B), with a Sástago key of 1520 catalogued as R10184. No images on PARES; DECODE has them. In print or claimed: see section 1. |

## 4. Leads for targets already on the tracker

- **Moray 1568**: the Add MS 33531 keys do not fit; no key is known.
- **Boswell 1643**: read with Robert Pitt's alphabet (Cyphersolver `boswell`). Closed.
- **Royalist 1646**: the letter of 13 May (Add MS 72438 f. 10) was read in part at Cyphersolver on
  26 December 2026 with a larger table for the same cipher (`charlesi1646nicholas`). The letter of
  21 May (f. 9) fits no known key.
- **Vich 1515** (AHN Estado 8715 N.73): Michael Brackx recovered the sign alphabet and many of the code
  groups; 84% of the words read, with long gaps, and Cyphersolver does not count it as read (`vich1515`).
  The clear minute was printed in full by Doussinague (1944), p. 520, which was not found online. A copy
  of that book would settle the rest.

## 5. What to do first

1. **The Genoa embassy at Simancas** (section 3). Still the largest open body here, with images on PARES,
   and keys now exist for four periods. 316 units of 1534–1614 remain, 230 of them not even listed at
   Cyphersolver. Start with one letter of Pedro de Mendoza from Estado 1414 (1581): transcribe a page
   blind, then try Cp.30, which read his letter of November 1580, and Cg.12, which reads those of 1582
   and 1585. Look first for a contemporary decipherment filed in the same legajo; several of these
   letters have one. Others are working in these legajos, so claim the letter before transcribing.
2. **Fernández de Córdoba 1628–29** (BNE MSS/1870): fourteen items described as ciphered, none worked
   at Cyphersolver (two of July 1628 are its entry 11980). His letters of 1622 in MSS/1868–1869 carry the
   decipherment written over the cipher and may give the key. Check the Biblioteca Digital Hispánica for
   the volume first.
3. **Royal Academy of History, 1522–24**: match the 72 unworked records by sender against the Sánchez,
   Lope Hurtado, Soria and Sessa keys. Needs the DECODE login.
4. **Ferdinand to Juan II, 1470–78** (BNE MSS/20211/56, 98, 123): three letters partly in cipher, with
   ten glossed siblings.
