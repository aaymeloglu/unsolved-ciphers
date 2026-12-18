# Repository instructions

The work here was done by LLM agents (Claude Code, Codex, and Gemini through Antigravity) with a
person checking it. Everything an agent needs to reproduce a result or add one is in this
repository: these instructions, `CONVENTIONS.md`, the tools and the verifiers. Nothing depends on a
private note. Every
reading in this repo came from finding something outside the ciphertext: a surviving key, a draft
in clear, a contemporary gloss, a printed edition, or word boundaries plus a period lexicon. Blind
cryptanalysis of a short nomenclator read nothing on its own. Most of the time lost went to three
things: attacking items that were already solved in print, waiting on image access, and running
solvers whose negative results meant nothing because no control had been run.

Read these before touching a target:

- `CONVENTIONS.md`: the evidence standard (grades H/C/S/M/I, matched controls, printed editions
  first, absolute dates) and, in section 7, how words are counted and what clears the 95% bar.
- `TARGETS.md`: every target touched, its status and next step. `CATALOGUE.md` section 5 is the
  queue of new leads from the DECODE, BNE and PARES sweep.
- `cipherkit/README.md`: the shared solver package. New scripts import it rather than copying a
  scorer from another folder.

This file covers what has to be available for any of that to work.

## Capabilities to have before you start

**1. Reading images.** Nearly every target starts with a transcription made by looking at the
manuscript: Moray from the DECODE page image, Ferdinand from photographs of the cipher and its
draft, Starhemberg by collating photographs against a published digit transcription. Other
people's transcriptions are a starting point, not ground truth; the Moray list transcription
conflated two glyphs, and one Tomokiyo file used his own symbol IDs where we assumed ciphertext
numbers. A model that cannot view a local JPEG can still run the solvers on an existing
transcription, but it cannot make or check one.

**2. A shell, Python 3.12, and uv.**

    uv sync --frozen
    uv run pytest -q
    uv run python -m cipherkit.corpora fetch fr     # period corpus into corpora/ (gitignored)

Pillow is the only runtime dependency. Corpora are fetched from Gutenberg and Internet Archive
OCR and cleaned at fetch time; after any change to the cleaner, refetch with `--force` (a cache
stamp enforces this).

**3. Plain outbound HTTP.** Most sources answer a GET: archive.org `_djvu.txt` full text for the
printed editions, Gutenberg, DECODE record metadata (public without login), Gallica IIIF, the
Biblioteca Digital Hispánica, PARES. The printed-edition check in `CONVENTIONS.md` section 3 is
almost entirely archive.org text search, and it is the step that caught Richelieu 1629 (Avenel
1858) and Worcester 1526 (State Papers VI) before a solver was wasted on them.

**4. DECODE, through `tools/decode.py`.** Most targets here are DECODE records
([de-crypt.org](https://de-crypt.org/)). Fetch them with the tool, not by hand:

    python3 tools/decode.py meta R8345      # metadata, image and attachment names; no login
    python3 tools/decode.py fetch R8345     # everything, into decode-private/R8345/ with a manifest

Records marked Public serve full images with no account at all. Attached documents, and images
from restricted holdings (British Library, The National Archives and others), need a login. When
one is needed and none is stored, `fetch` downloads what it can, exits 2, and prints what to do:
ask the user once for their DECODE username and password, and store them with
`python3 tools/decode.py login`. Run that yourself; with no terminal attached it opens a form in
the user's browser, so the password never passes through the conversation. In a session with no
local browser, the user pastes the login in chat and you pipe it to
`login --username USER --password-stdin`. Either way it is verified against DECODE and saved to
`~/.config/decode/credentials` (mode 0600, outside the repo), and every later session and every
subagent uses it without asking. `DECODE_USER` / `DECODE_PASSWORD` in the environment override
the file. Do not read the credentials file yourself; call the tool.

Access to restricted holdings is granted per account by the DECODE team. If an account lacks it,
`fetch` exits 4 and says so; offer the user a drafted request to the project lead (the tool names
her), and meanwhile look for a public copy of the manuscript in the holding library's own viewer.
Once access is granted, rerun the fetch; the tool logs in again by itself. Many attachments
labelled "Key" are Tomokiyo's reconstructed alphabets for a different letter, and a few are
modern worksheets: check what an attachment is (`meta` shows its label and category) before
testing it as a key.

Exit codes: 0 done, 2 no login stored, 3 login refused, 4 no permission for some files,
5 network or unknown record.

**5. A browser, for what HTTP will not do.** British History Online and HathiTrust refuse curl
(CAPTCHA and 403) but work in a browser; so do some publisher PDFs behind a cloud challenge. We
used the Aside CLI; Playwright or a Chrome extension driver does the same job. Use it to fetch,
not to think: transcription and analysis happen locally on the downloaded files.

Never point a browser or scraper at books.google.com page views; a burst captcha-walls the network
for hours. If you need Google Books, use the Books API with a key and read the passage in an
archive.org copy of the same scan.

**6. Parallel subagents, if the harness has them.** They earn their keep in two places.
Independent transcription passes: Ottobon was read by three separate agents from the public BNE
scans and their outputs compared, and the Debosnys audit used a fresh-context reviewer given
anonymous crops and no prior labels. `cipherkit.transcribe compare` and `consensus` merge the
passes. And source audits: one agent per printed edition or archive catalogue, since they are
independent.

**6a. A person, for the signs the machines doubt.** When blind passes disagree about a sign, or one
gives an alternative, a person can settle many of the cases in a few minutes. `tools/sign_check.py`
puts each doubted place in front of them with no candidate reading and records the answers:

    python3 tools/sign_check.py build boxes.json --images decode-private/<work> --out decode-private/<work>/check
    python3 tools/sign_check.py record answers.txt places.tsv -o <target>/human.tsv --by "Name" --date YYYY-MM-DD

1. List the doubted places from the frozen transcription and the blind passes (every `{a/b}`, every
   alternative a single reader gave, every edit made after the freeze).
2. Have an agent find each one on the page images and write `boxes.json` (crop box and the sign's
   extent, in page pixels). It must look at every crop it makes; a tick under the wrong group is
   worse than no check. Notes may say which mark is meant ("the struck group"), never what it reads.
3. `build` makes one local page with the crops embedded. Give the person its path; do not open a
   window on them and do not publish it, since the crops are the archive's images.
4. `record` compares the pasted answers with the reading the decode uses. Only `same` (a full
   reading equal to it) settles a place. `partial` and `edit` settle nothing, and `differs` is
   evidence to weigh: decode both ways and report it, never overwrite the person or the decode.
5. Commit `human.tsv`, have `verify.py` read it, and say in the README who read what.

Expect less than the count of places suggests: a word can sit on several, and words that are
probable for an inferred value stay probable. In `venetian-cifer-1624`, 34 places gave 19 settled
and moved 13 of 266 cipher words to sure.

**7. A different model for review.** Overclaiming is the characteristic failure here, and the model
that wrote a reading does not catch it in its own work. The forms it takes: word-like output from
an annealer presented as plaintext (shuffled Gun Wa ciphertext also yields convincing fragments),
a conjecture promoted into the key because it completes a sentence, a partial gloss written up as
a complete solve, or "nothing found" written up as "unsolvable". Ottobon was deciphered by Codex
and reviewed by Claude, which disputed several readings and found the title-page note on who
broke it in 1589. Have the other model check every claimed reading against the image and the key
before anything is published.

Run the reviewer read-only, with a shell, on the target folder and the page images, before the
pull request. Ask it to: recount the words from the files; say which words counted as read are
not words or lack a letter; check each edit and whether any is unnecessary; read a dozen groups
from the image before opening the transcription; compare the clear words and the translation with
the image; and list every README claim the files do not support. Read its whole answer. One
reviewer is enough unless the result is within two words of the 95% bar; then use two different
models, because each has caught count-changing errors the other missed. Invocations that work
headless:

    codex exec --sandbox read-only "<prompt>" < /dev/null
    agy -p "<prompt>" --sandbox --add-dir <image folder> < /dev/null    # no --mode flag: any --mode value blocks its shell

A finding that changes a count is applied before the pull request, and the README says which
reviewer found what.

What a reviewer says it sees in the image is its observation, not yours. Before it goes into the
README as a plain statement, look at the image yourself; otherwise attribute it to the reviewer
or leave it out.

## What you do not need

No paid databases, no archive visits, no OCR or image-processing libraries beyond Pillow (the
model reads the page; `cipherkit.transcribe` cuts it into line strips), and no email access until
there is a result to report.

## Reading with a surviving key

This is the route that has produced complete readings, and it is a procedure, not a search. The
six Dörffler folders follow it and `cipherkit/keyread.py` enforces the mechanical part.

1. **Pick a sibling of something already read.** A document in the same hand and key as one a
   project has accepted as read, where the key that read it is published. Look at the page
   for a decipherment between the lines first: if one is there the result is `verified`, not
   deciphered (`CONVENTIONS.md` section 7), it adds a passage to an existing Cyphersolver row
   and moves none of their counts. Say so to the person before starting. Check how the neighbour
   was read and that its key applies. Prefer right-hand pages (left-hand line ends run into the
   binding) and a text that is all on the pages you take. Look at the gutter of the page image
   before you commit to it: a list of coded pages does not show which line ends are lost. A
   rough hole forecast from someone else's transcription does not predict the result; the
   writer's own error rate decides it.
2. **Transcribe blind, twice.** Two agents, each with the page image and nothing else: no key, no
   decode, no other file, its own folder. A third reads only the lines where they differ. Give
   crops no candidate reading. If the readers also see a contemporary decipherment on the page,
   say so: they were then not blind to the plaintext.
   If the same passage stands in a second copy (Dörffler sent the King and the Chancellor the
   same passage on the same day, `dorffler-1684/`), write down before any reading which copy is
   counted, and give the other to separate readers as a witness. It can show that a doubtful
   group was a reader's misreading; it cannot repair a group the counted copy has wrong.
   If groups stand outside the lines (a marginal addition, `dorffler-1690/`), have the readers
   give them their own row and describe the signs in the ink that could place them, without
   being told there are any. Write down beforehand where they go if no sign is found and what
   that costs in words; the sense of the plaintext is not a ground for moving them. Count that
   cost by the rule's own wording: a word moved out of its place in the sentence is not read, so
   the displaced words are holes along with the word they split.
   If the page begins or ends inside a word (`dorffler-1683-03/`), have the same readers read
   the groups that carry its other half, on the facing page or the next, as rows of their own,
   and freeze those rows with the page in a file of their own whose hash a script checks. Write
   down beforehand that the split word counts as read only if both readers give the same
   completing groups, whole: a group with a digit in the binding fold makes the word a hole,
   whatever the sense wants there. Give the count with each split word as a hole as well.
3. **Fix the rule, then freeze.** Before decoding: the first reading of a group is the one most
   readers gave first, and every other reading any reader gave is kept after a slash. Write
   `transcription.txt`, hash it, and put the hash in `verify.py`. Nothing in it changes afterwards.
4. **Apply the key unchanged.** Everything that departs from the frozen first reading goes in
   `edits.tsv`: `alt` (a reading a blind reader gave), `slip` (one digit changed, same length).
   A group no reader could read is frozen as `?`; it decodes to `_` and its word is a hole. So
   does a group whose number the key has no value for: do not edit it into the word wanted.
   A correction to the key goes in `key-corrections.tsv` with its grounds, never into `key.tsv`;
   test it against every use of those codes you can find, and say what the count is without it.
5. **Cut the output into words** in `words.txt`, `?` for a hole, `~` for a word read with a
   slip and `^` for a word that reads only with an `alt` edit, by the rule in `CONVENTIONS.md`
   section 7. Call `keyread.main(here, sha, probable=True)` in the folder's `verify.py`: it
   counts every `^` word as a hole, refuses an `alt` edit in an unmarked word, and writes the
   count with those words read beside the headline. The six Dörffler folders made before
   18 December 2026 do not pass `probable` and count such words as read; do not copy their
   `verify.py`. Run the verifier with `--write`.
   Before an odd spelling is left unmarked, show that it is the writer's or the period's:
   count his uses of it in whatever transcription of his other pages exists, or cite print of
   the time. A form found once and attested nowhere is a hole. Name these words in the README
   beside the figure, and give the count with them as holes.
6. **Compare with any independent transcription** of the same page, group by group, and report
   the agreement and what it has at each edit. Where it already has the corrected digit, the
   "slip" is probably a reader's misreading, and so it is where the reviewer of step 8, reading
   the group from the image before opening any file, gives the digit the word wants (209 for 109
   and 107 for 102 on `dorffler-1689-04/`, where a stroke of the hand between the lines crosses
   the digit). Do not write that the cipher itself is wrong at such a place, and do not guess at
   a misread digit form without the image: have the reviewer look. Where reviewers disagree on
   the digit at a slip, the word is probable by Cyphersolver's rule until a person looks, so
   give the count with those words as holes beside the headline (`dorffler-1685/`, 199 of 210
   against 202), and say so if that puts the page under the bar.
7. **Search for a printed edition** (archive.org and Google Books full text for the distinctive
   phrases and names) and record what was searched and found.
8. **Have a different model review it** (capability 7 above), apply what holds, then open the pull
   request with the folder, its CI line, the index row and the reading page together.
9. **Offer the person the doubted places** (`tools/sign_check.py`): every `alt` group, and the
   slip groups when the slips are what hold a page over the bar. Only a person's reading moves
   a doubtful sign to sure.

## Before you attack a target

1. **Check it is still open.** Search the cipher's name, then the sender's standard printed
   correspondence on archive.org, then the calendars, then the source list's comment threads and
   r/codes. Two other projects sweep the same lists:
   [dbourdeau/cyphersolver](https://github.com/dbourdeau/cyphersolver) and Robert Pitt's
   repositories. Check both. Six targets on the tracker turned out to be `found-solved`.
   Cyphersolver's `catalogue.json` is not that check: an entry stays listed as open, with no
   pointer to its target, long after the target is solved (the Kronauer album, catalogue
   2836, has `targets/kronauer1784` and `kronauer1784b`). Grep the whole repository for the name, the shelfmark and
   the catalogue number (`git grep -l -i <term> origin/main`, with no `head`) and look through
   the folder names under `targets/`. A hit under `targets/` or `docs/people/` means it is taken.
   If the aim is a new row in Cyphersolver's results, check the key as well: they keep one row
   per key or cipher system, so a further letter in a key they already hold adds a passage to
   that row and no row of its own (the Paets letters of 1673 to 1675, the Dörffler despatches).
   If the aim is a complete read, count the holes the text can afford before starting: the bar
   is 95% of cipher words, so N words allow N/20 holes (two for any text under 40 words), and
   every slip of the writer's is a hole however sure the sense, and so is every word that
   reads only by a reader's second reading of a sign. A handwritten private message of 30
   words allows two (the Deutschlandsberg postcard had nine). Prefer printed ciphertext, a
   practised clerk, or a text long enough that a few slips leave it over the bar.
2. **Look for a key or a crib.** DECODE key records for the same correspondents and years, drafts
   in clear (Ferdinand's came from DECODE R954), contemporary glosses in the printed edition
   (Vande Perre), printed decipherments of other letters in the same key (Royalist 1646 via
   Evelyn). This is where the readings came from.
3. **Transcribe from the image**, with `{a/b}` at every doubtful sign. Never silently repair the
   ciphertext; repairs live in their own file and are graded I.
4. **Then solve**, running a matched control first (`cipherkit.controls.matched_control`). If the
   solver cannot read a synthetic text of the target's length and symbol density, it will not read
   the target, and more restarts will not change that. Homophonic nomenclators under about five
   tokens per symbol did not fall to statistics anywhere here (Boreel, Boswell, SP 53/16); Debosnys
   took eleven rounds to establish that its controls fail. Go find more text or a key instead.

## Network quirks that cost a run

| Symptom | What is happening |
|---|---|
| A DECODE image downloads as a small PNG saying "Insufficient permissions" | That is filesrv's answer to anything it will not serve, with HTTP 200. `tools/decode.py` detects it and reports exit 4 rather than saving it. |
| British History Online CAPTCHA | Blocks curl and WebFetch. Use a browser. |
| HathiTrust 403 | Same; a browser gets the page. |
| PARES TLS error | Incomplete certificate chain; curl gets through. The "Ver Imágenes" flag in results lists is unreliable; count pages in the viewer instead. |
| archive.org `_djvu.txt` 404 on a filename with spaces | The space has to be double-encoded as `%2520`. |
| `cipherkit.corpora.fetch` fails with `CERTIFICATE_VERIFY_FAILED` | The uv-managed Python does not use the system certificate store on some machines. Fetch the same URLs with curl (`corpora._download` can be replaced by a function that shells out to it). |
| A period corpus is garbage | Fraktur OCR (Arneth) is unusable. `clean_ocr` drops lines by language markers; check `describe(lang)` before trusting a model. |
| Archivio di Stato di Firenze (`archiviodistatofirenze.cultura.gov.it`, `cultura.gov.it`) times out | Some days it answers only Italian IP addresses (13 and 15 Nov 2026), other days anyone (14 Nov). Use an Italian exit: a VPN, or a rootless WireGuard-to-SOCKS proxy (e.g. wireproxy with a WireGuard config from a VPN provider) so only the fetch goes abroad, then `curl --socks5-hostname` or `FETCH_PROXY=socks5h://... python3 milan-1494/fetch_images.py`. Python urllib cannot use SOCKS. Its images are natively 1272 px wide; there is no larger version to find. |
| `transcribe layout` finds no lines | Photographs with a dark frame or a curled sheet. Try `--crop auto --flatten --slabs 4`; Ferdinand's R1889 needed all three. |

## Quick start

    uv sync --frozen
    uv run python -m cipherkit.corpora fetch all
    python3 tools/decode.py fetch R4736                 # a public record: no login needed
    uv run python -m cipherkit.transcribe layout page.jpg -o page.layout.json
    uv run python -m cipherkit.transcribe strips page.layout.json -o strips/
    # read the strips, transcribe with {a/b} alternatives, then solve with a control first

Pick the next target from `TARGETS.md` ("What to do next") or `CATALOGUE.md` section 5. A target
folder gets a `README.md`, the transcription as read, the key, and a `decode.py` or `verify.py`
that reproduces the reading and exits non-zero if it is stale (`CONVENTIONS.md` section 5). Add
the verifier to `.github/workflows/ci.yml`, update the row in `TARGETS.md` and the root
`README.md`, and record the attempt whatever the outcome, so negatives stay visible.

Every target folder also gets a row on the Pages index in the same pull request: add it to
`index()` in `docs/_build_site.py`, update the legend counts, and regenerate. This holds
whatever the outcome. An open or failed attempt gets a row with the `Open` or `Partial` pill and
a link to its folder. A text that is read or read in part also gets its own reading page in the
same pull request (`docs/_dorffler.py` is the model for a keyed reading: one `PAGES` entry per
folder, built from the folder's own files).
`tests/test_site_index.py` fails if a folder has no row.

    uv run pytest -q && uv run python docs/_build_site.py

## Sending a result to Cyphersolver

Only after the pull request here is merged and the repository owner asks. Start from their current
`main` and reread their `CONTRIBUTING.md` and pull-request template each time. The count is
already theirs (`CONVENTIONS.md` section 7), so the figures must match. One folder per target
under `targets/`, laid out like an accepted one (`NOTES.md` with `## Transcription doubts`,
`## Remaining gaps` with a blocker word on each line, `## Escalation`; `VERIFY.md`; `decode.py`;
`profile.json`; the working files under `work/`). Run `docs/_check_profile.py`,
`docs/_check_writeup.py` and `docs/_check_reading.py` on the folder and paste the real last line
of the third; do not re-punctuate a reading to move it. Do not edit their `catalogue.json`,
`research/leads.json` or generated site files, and leave `reading_review` to their reviewer. Link
the upstream pull request from the README here, and if their review changes a count, change it
here too.

## House rules

Agents open pull requests; the repository owner merges them.

Do not commit images from DECODE or the British Library, or any image whose licence does not
allow it. DECODE downloads stay in `decode-private/` (gitignored); `tests/test_decode_tool.py`
fails if a DECODE image or attachment is tracked. Our own transcriptions made from those images may be published with a provenance note
saying the image is not redistributed.

Do not email archives, libraries or list maintainers from a research run. Reporting is a separate,
deliberate step.

Say what was checked and what was not. A README distinguishes what a search excluded, what
returned nothing, and what could not be reached. A negative result appears next to its matched
control. Dates are absolute ("18 Sept 2026", never "yesterday").

### Public pages describe current beliefs

Every public page must be self-contained and state the current reading, evidence, uncertainty,
and attribution. Assume the reader has never seen a previous version. Do not narrate changes to
the page or refer to superseded claims: avoid phrases such as "the earlier argument is
withdrawn", "we previously read", "now corrected", or "the old reading was wrong". State what the
evidence supports directly, and replace obsolete claims wherever they appear, including tables,
notes, summaries, and generated content.

Preserve provenance and research history in explicitly identified audit files and Git history.
Current alternatives, literal output versus editorial repairs, source-transcription differences,
historical events, independent prior work, and experimental controls are substantive evidence,
not page revision history; keep them when useful and explain them without assuming an earlier
page.

### Public pages are written for a reader, not for the rules

A page on the site says what the text is, what it means, how sure the reading is and what is
still open, in the words a historian would use. The rules the work was done under, and the fact
that they were followed, stay in the folder README and its audit files. Before a page is
published, read every sentence on it and cut or reword:

- protocol terms: "held-out", "frozen", "the 95% bar", "set beforehand", "matched control",
  grade letters used without their meaning, "forced", "lenient". Say what was done and what it
  showed: "tried on a letter whose text is in print, the method agreed with it at 84%".
- denials of claims nobody made: "coverage is not verified accuracy", "no claim of a first
  decipherment", "not a complete translation" repeated under every passage, "is not adopted".
  State the limit once, as a fact.
- instructions to an editor that ended up in a note: "Mark restorations.", "Retain...", "Do not
  add...", "no null is invented".
- how the page or the work was produced: "this page is generated from", file names in running
  text (`reading.txt`, `verify.py`, `key.json`), verifier and hash talk, "independently
  reviewed", which agent did which pass, image sizes, pasted script output.
- who vouches for a sentence: "that identification is mine", "from my own knowledge and not
  checked". Either state the fact or mark it as uncertain.
- the same caption or caveat under every section. Give it once.

Shortening must not strengthen a claim: an unread word stays unread and a conjecture stays a
conjecture. Notes in data files that a page prints (`apparatus.json`, `repairs.json`,
`passages.json`, transcription TSV notes, key `basis` strings, README sections a generator
reads) are page text and follow the same rule. When such a note also records something the next person working on the
cipher needs (a fact that was not checked, a search that was not made, a value that must not go
into the key), move it to a part of the folder README the page does not print. Do not delete it. Link labels name what the reader gets ("Key and
method"), not the file.

When updating a reading, audit all public pages for this rule. Edit the source generators
(`docs/_build_site.py` and the per-target `docs/_*.py` modules) or the Ottobon source
(`ottobon-1589/reading.html`), then regenerate with `python3 docs/_build_site.py`. Check generated
pages as well as their sources. Run the checks in `.github/workflows/ci.yml` before publishing.
