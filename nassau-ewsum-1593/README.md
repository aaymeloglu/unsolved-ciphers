# Willem Lodewijk van Nassau to Caspar van Ewsum, 1593-1594

Seven enciphered military dispatches from **Willem Lodewijk, Count of Nassau** (Stadtholder of Friesland) to **Caspar van Ewsum**, written between June 1593 and May 1594 during the campaigns around Coevorden, Drenthe, and Groningen. All seven survive in the Groninger Archieven (**696 *Familie van Ewsum*, inv. 201**, formerly inv. 224) with no contemporary interlinear decipherment. They are catalogued as open in `dbourdeau/cyphersolver` under **Catalogue IDs 8924-8930**.

The original cipher key survives separately in the Koninklijk Huisarchief (The Hague), **KHA A23-311**, titled *"Eusum"* / *"Ewsum"*, in three contemporary copies (scans 012, 074-075, and 086-092): a 24-letter geometric box-and-dot alphabet, 31 barred or stemmed box null shapes in `key.tsv` (*nulles*), and a nomenclator for places, commanders, and military units.

## Result

**Substantially deciphered (all seven letters read substantially with the surviving KHA A23-311 key, 18 December 2026).** No published decipherment or transcription of any of the seven letters was found in print or online.

Following `CONVENTIONS.md` section 7 (`cipherkit/keyread.py` with `probable=True`), every word is counted strictly against the frozen blind transcription without silent repair; words requiring a blind reader's second reading (`alt`) are marked `^` and counted as holes, and words with a scribal dot or wall slip are marked `?` and counted as holes:

| Catalogue | Date | Place | Archive scan | Signs | Cipher words | Strict read | With blind alts | Holes (prob) |
|---|---|---|---|---:|---:|---:|---:|---:|
| 8924 | 26 June 1593 | Leeuwarden | [scan 18](https://proxy.archieven.nl/0/4D49FC55631B4CB7E0630132A8C0DAB3) | 753 | 102 | 62 (60.8%) | 68 (66.7%) | 40 (6) |
| 8925 | 12 July 1593 | Leeuwarden | [scan 1](https://proxy.archieven.nl/0/4D49FC55630A4CB7E0630132A8C0DAB3) | 394 | 81 | 55 (67.9%) | 63 (77.8%) | 26 (8) |
| 8926 | 3 August 1593 [1] | Leeuwarden | [scan 3](https://proxy.archieven.nl/0/4D49FC55630C4CB7E0630132A8C0DAB3) | 550 | 93 | 42 (45.2%) | 54 (58.1%) | 51 (12) |
| 8927 | 3 August 1593 [2] | Leeuwarden | [scan 19](https://proxy.archieven.nl/0/4D49FC55631C4CB7E0630132A8C0DAB3) | 207 | 28 | 19 (67.9%) | 21 (75.0%) | 9 (2) |
| 8928 | 28 August 1593 | Wedde | [scan 7](https://proxy.archieven.nl/0/4D49FC5563104CB7E0630132A8C0DAB3) | 129 | 24 | 14 (58.3%) | 16 (66.7%) | 10 (2) |
| 8929 | 20 September 1593 | Coevorden | [scan 12](https://proxy.archieven.nl/0/4D49FC5563154CB7E0630132A8C0DAB3) | 465 | 81 | 44 (54.3%) | 46 (56.8%) | 37 (2) |
| 8930 | 3 May 1594 | int Leger t'Ommen | [scan 16](https://proxy.archieven.nl/0/4D49FC5563194CB7E0630132A8C0DAB3) | 488 | 71 | 51 (71.8%) | 53 (74.6%) | 20 (2) |
| **Total** | **1593-1594** | | **7 letters** | **2,986** | **480** | **287 (59.8%)** | **321 (66.9%)** | **193 (34)** |

If the 14 singleton period spellings listed below are also counted as holes (until external dictionary citations are attached to every form), the strict total is **273 of 480 (56.9%)**.

**Why the frozen counts fall short of the 95% bar:** High-magnification inspection of five scans (`8924`, `8925`, `8927`, `8928`, `8930`) shows two distinct error sources. First, the 1593-1594 clerks themselves omitted or added an interior dot on many letters (for example *secolhi* for *secours*, *encellentie* for *excellentie*, *ceppel* for *Meppel*, *fehden* for *perden* in `8924`; *moninge* for *meninge*, *betanste* for *bekanste*, *schicten* for *schicken* in `8925`; *ii* for *is*, *tet* for *tot* in `8927`; *mert* for *wert*, *preaduehteren* for *preaduerteren* in `8930`). Because 15 of the 24 alphabet signs differ only by interior dot counts (0, 1, or 2 dots) and Dutch words average ~5 letters, even a 3-4% independent per-letter scribal dot-slip rate leaves only ~81.5-85.9% of words unaffected; under `CONVENTIONS.md` section 7 (matching Cyphersolver's precedent on `rauchhaupt1580`), single-letter pigpen dot slips count as holes. Second, many remaining holes are blind machine-reading errors on tiny interior dots and dot-versus-bar distinctions (`TLB1` vs `N_E`, `LTR1` vs `N_A`). No human `sign_check.py` pass has been run yet to separate those two groups systematically across all seven letters.

**Per-group grades (`CONVENTIONS.md` section 1):** Of 2,986 signs across the seven frozen transcriptions, 2,979 are graded **H** (read directly from the surviving KHA A23-311 key tables: 23 of the 24 alphabet cells occur in the primary transcriptions, with `LBR2 = z` unattested, plus attested *nulles* and nomenclator symbols), 6 are graded **M** (five paper-patch losses `?` on `8929` L05 and one unmapped narrow glyph `S_NUM_1` on `8930` L09), and 1 is graded **I** (`S_NUM_96` -> `S_NUM_98` on `8930` L10, an open-top 16th-century cursive `8` matching KHA scan 075 `98 = die viandt`, still counted as two holes `?die ?viandt` in `words.txt`).

## Historical summary

The seven letters document Willem Lodewijk's northern front operations between the summer of 1593 and the relief of Coevorden in May 1594:

1. **26 June 1593, Leeuwarden (`8924`):** Willem Lodewijk reports receiving reinforcements from His Excellency (Maurice of Nassau) and plans to reach **Meppel** on 2 July with eight companies of cavalry, fifteen banners of foot, and two demi-cannons (*halue corteuwen*) to resupply the castle and drive the enemy from **Ruinen** and **Ter Klencke**. He asks whether the enemy has improved or fortified the road by **Schoonebeek**, and requests local guides to bring the convoy past **Steenwijcks huis**.
2. **12 July 1593, Leeuwarden (`8925`):** Intending to send troops for the defence of the castle as soon as the enemy crosses the Rhine, he orders Ewsum to send trustworthy soldiers who know the marsh paths across **Twente** and **Drenthe** to guide them safely. In a postscript, he approves Ewsum's proposal concerning making a `[pu]t` (probable well; the first two signs of PS2 are blurred) by the gate as soon as the enemy crosses the Rhine.
3. **3 August 1593 [letter 1], Leeuwarden (`8926`):** Willem Lodewijk plans to leave Leeuwarden on 4 August to reach **Zwolle** on the 9th. He tells Ewsum to summon guides from the **County of Bentheim**, notes that he has arranged intelligence couriers from the **Oldambt** to Coevorden, and instructs him to keep two of the best artillery pieces ready in case enemy cavalry cross the marsh.
4. **3 August 1593 [letter 2], Leeuwarden (`8927`):** Following a clear French billet quoted above the cipher (*"A cest instant m'est venu le billet cy joincte de monseigneur le Conte Herman de Bergues..."*), Willem Lodewijk orders Ewsum (in clear) to interrogate the prisoner and send a full report by the 9th at **Zwolle**, and (in cipher) to have reliable guides waiting at **Coevorden** by the 11th.
5. **28 August 1593, Wedde (`8928`):** Asking (in clear) for hourly reports on the enemy's crossing of the Rhine, Willem Lodewijk writes that he intends to bring the army thitherwards and asks that same day whether they can block the enemy's passage toward **Groningen**.
6. **20 September 1593, Coevorden (`8929`):** Willem Lodewijk writes that he has not yet been able to send what Ewsum requested and asks whether **Jan van den Sande** has arrived with the convoy (the verb `is [...g..omen]` crosses a paper repair patch on L05). He urges holding **Gramsbergen** as long as possible to provision **Coevorden**; if it cannot be kept with a garrison, he asks what means there are to demolish Gramsbergen utterly.
7. **3 May 1594, camp at Ommen (`8930`):** Written three days before the relief of Coevorden, he warns that the last convoy will depart early the next morning and orders scouts sent to **Emlichheim** (*Emlcamp*) as before so that, if any trouble from `[die viandt]` (transcribed as `96` in blind reading and matched to KHA `98 = die viandt`) arises, they can forewarn his brother **Philips van Nassau** with the convoy in all diligence (and likewise notify the cavalry camp).

## Sources and prior-art check (18 December 2026)

- **Letters:** Groninger Archieven, 696 *Familie van Ewsum*, inv. 201 (formerly inv. 224), [inventory and 23 scans](https://www.archieven.nl/nl/zoeken?mivast=0&mizig=210&miadt=5&miview=inv2&milang=nl&micode=696&minr=917468&miaet=1). Native full-resolution JPEGs were inspected locally and are not committed to this repository; only our own transcriptions are published here.
- **Surviving key:** Koninklijk Huisarchief (The Hague), **KHA A23-311**, scans 012, 074-075, and 086-092 (titled *"Eusum"* / *"Ewsum"*). Images were inspected locally and are not redistributed.
- **Prior-art audit:** Checked 18 December 2026 across:
  - Arnout Zeller (RUG / Groninger Archieven, *Tijdcapsule Van Ewsum*), *"Geheimen op schrift: Geheimschrift in het familiearchief Van Ewsum"*: mentions the 1593-1594 Willem Lodewijk-Caspar van Ewsum letters in one sentence without key, transcription, or decipherment (its decipherment discussion covers Johan van Ewsum's 1533-1536 register, inv. 595).
  - G. Groen van Prinsterer, *Archives ou correspondance inédite de la maison d'Orange-Nassau*, 2e série, tome I (1584-1599), Utrecht 1857: zero mentions of Ewsum (J. A. Feith only discovered the Ewsum chest in Groningen city hall in 1893).
  - C. P. L. Rutgers (1899 inventory, inv. 224), M. Hartgerink-Koomans (*Het geslacht Ewsum*, 1938), DBNL, *BMHG*, *De Vrije Fries*, *Nieuwe Drentse Volksalmanak*, Karl de Leeuw (*Cryptology and Statecraft in the Dutch Republic*, 2000), DECODE, HistoCrypt, *Cryptologia*, and `dbourdeau/cyphersolver` (catalogue 8924-8930 open, zero PRs or claims).
  - **Result:** No published decipherment or transcription of any of the seven letters was found.

## The KHA A23-311 "Ewsum" key (`key.tsv`)

### 24-letter geometric alphabet (KHA A23-311 scans 012, 074, 086)

| Cell walls | 0 dots | 1 dot | 2 dots |
|---|---|---|---|
| Top + left (`TL`, `┌`) | `a` | `k` | `t` |
| Top + left + bottom (`TLB`, `⊏`) | `b` | `l` | `u` / `v` |
| Left + bottom (`LB`, `└`) | `c` | `m` | `w` |
| Left + top + right (`LTR`, `⊓`) | `d` | `n` | `x` |
| All four walls (`BOX`, `□`) | `e` | `o` | `y` |
| Left + bottom + right (`LBR`, `⊔`) | `f` | `p` | `z` (unattested in these 7 letters) |
| Top + right (`TR`, `┐`) | `g` | `q` | - |
| Top + right + bottom (`TRB`, `⊐`) | `h` | `r` | - |
| Right + bottom (`RB`, `┘`) | `i` / `j` | `s` | - |

### Nulls and nomenclator signs attested in the seven letters

- **Nulls (`nulles` on KHA scans 012, 074, 086):** 31 barred, bisected, double-stemmed, and extended-stem box forms listed in `key.tsv`.
- **Nomenclator signs attested in the seven letters (KHA scans 075, 088, 090, 091):**
  - `S_CIRC_DOT` (`⊙`) = **Groningen** (`8928` L04)
  - `S_CIRC_CROSS` (`⊕`) = **Coevorden** (`8929` L08)
  - `S_DRENTE` (looped figure-8) = **Drente** (`8929` L09)
  - `S_CIRCLE_DOWN_STEM` (`9`-like circle with descending stem) = **Gramsbergen** (`8929` L07, L16)
  - `S_OMEGA_TILDE` (omega with tilde) = **Jan van den Sande** (`8929` L05)
  - `S_TALL_CROSSED_A` (tall crossed A-like sign) = **Emlcamp** (Emlichheim, `8930` L07)
  - `S_NUM_98` (`98`, written with 16th-century open-top cursive `8`; blind readers transcribed `S_NUM_96` on `8930` L10, edited as `later` and counted as holes `?die ?viandt`) = **die viandt** (`8930` L10)

## Method and transcription procedure

1. **Pilot and micro-tile pipeline:** An initial pilot on wide 2x multi-line strips of `8925` and `8928` showed that vision-encoder downsampling dropped ~10% of tiny interior dots. We built an auto-deskewing 3x single-line micro-tile pipeline (~12-14 glyphs per row with 24% overlap) and a completely value-free geometric sign guide before running the canonical blind passes across all seven letters.
2. **Independent blind passes and freeze:** For each letter, two independent blind readers (given only the neutral shape guide and the 3x micro-tile sheets, with no key and no plaintext) transcribed every line from left to right. A third blind adjudicator resolved disagreements strictly from the ink. Each consensus transcription was frozen and SHA-256 hashed (`FROZEN.sha256`) before applying `key.tsv`. Across the 94 labelled rows of the seven transcriptions, the two blind readers achieved exact line-by-line glyph-count agreement on 93 of 94 rows (differing by one glyph on `8929` L07).
3. **Mechanical verification:** `uv run python nassau-ewsum-1593/verify.py` verifies all seven frozen SHA-256 hashes, applies `key.tsv` and `edits.tsv` via `cipherkit.keyread.check(..., probable=True)`, checks that `words.txt` reproduces every decoded character identically, and checks `decryption.txt`, `counts.json`, and `summary.json`.

## Editions and verification files

- [`key.tsv`](key.tsv) - canonical surviving KHA A23-311 key
- [`FROZEN.sha256`](FROZEN.sha256) - SHA-256 hashes of all seven frozen blind transcriptions
- [`verify.py`](verify.py) - mechanical verifier (`cipherkit.keyread`, `probable=True`)
- [`summary.json`](summary.json) - aggregated counts across all seven letters
- Per-letter folders under `letters/<id>/` (`8924` through `8930`): `transcription.txt`, `edits.tsv`, `words.txt`, `decryption.txt`, `counts.json`, and `reading.md` (Dutch edition + English translation).

## Period spellings left unmarked

Willem Lodewijk's chancery mixed 16th-century Eastern Dutch and Low German conventions (also visible in the clear cursive passages, e.g., *Datum Leewarden*, *gantz ernstlich*, *holden*, *oock*, *sulc*, *sult ghij*). Period spellings left unmarked in `words.txt` (attested in WNT/MNW and 16th-century Northern Dutch / Low German chancery usage) include: `heft` (*heeft*, `8924` L13/L18, 2x), `oeck` (*ook*, `8924` L08/L17, `8928` L04, 3x), `wt` (*uit*, `8926` L04/L09, 2x), `an` (*aan*, `8925` L09, `8926` L14, `8930` L04/PS1, 4x), and 14 singleton forms (`gnogsame`, `solde`, `uorby`, `opt`, `sulx`, `oick`, `tytlic`, `gode`, `broder`, `soueel`, `gerne`, `holde`, `sie`, `ruyneren`). Counting those 14 singleton forms as holes yields **273 of 480 (56.9%)** strict.

## Independent review

Read-only review by OpenAI Codex (`gpt-6.3-astra`, 18 December 2026) on the local repository files verified `verify.py` and recounted all seven `words.txt` files. Its findings were applied before the pull request:
- Split `?oftoio` in `8926` (`[a]f t[e] [gaen]`) into three holes (`?of ?to ?io`), changing `8926` from 42/91 to **42/93** and the corpus total from 287/478 to **287/480 (59.8%)**.
- Added the strict count with the 14 singleton period spellings treated as holes (**273/480, 56.9%**).
- Marked probable words (`*`) and explicit holes (`[Couoorden]`, `[e]rst`, `doc[h]`, `[die viandt]`) consistently across all seven `reading.md` editions and qualified `98`, `[pu]t`, and the `8929` paper patch on the public reading page.
- Corrected README counts to 23 attested alphabet cells (`LBR2 = z` absent), 31 null shapes in `key.tsv`, 94 labelled rows (93/94 exact glyph-count match), and corrected the 3-4% independent dot-slip range to 81.5-85.9%.
- Removed protocol wording and repeated per-letter caveats from the public pages.
- **Not verified by Codex:** The original Groninger Archieven and KHA manuscript scans (stored outside git) and external web/dictionary searches were outside Codex's offline read-only sandbox.
