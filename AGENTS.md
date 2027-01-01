# Repository instructions

Attempts on historical ciphers, done by LLM agents (Claude Code, Codex, Gemini) with a person checking
the work. This is the only instruction file. The rest of what you need is in the repo:

- `CONVENTIONS.md`: evidence grades, matched controls, printed-edition checks and, in section 7, the
  word-counting rule and the bars (85% deciphered, 50% substantially deciphered). The counting is
  Cyphersolver's: never count words more loosely or more strictly than they do. The bars are ours, ten
  points above theirs.
- `TARGETS.md`: status and next step for every target touched. `CATALOGUE.md` section 5: the
  DECODE/BNE/PARES lead queue (refresh with `catalogue/upstream_status.py` before choosing from it).
- `cipherkit/README.md`: the shared solver, corpus, transcription and key-verification package.

**What to read.** Everyone: "Standing rules". Finding or starting a target: "Choosing a target". Working
on a text: "Reading a text" and "Review". Changing `docs/` or anything a page prints: "Public pages".

## What counts as success

[Cyphersolver](https://github.com/dbourdeau/cyphersolver) (`dbourdeau/cyphersolver`, "upstream" below) is
the shared ledger for this field. The best outcome is a text nobody has read, deciphered: 85% of cipher
words here, 75% there. Its headline figures are separate, so say which one a target would move:

| Upstream figure | What moves it |
|---|---|
| Messages, complete or partial | A distinct message read, with a new key or a known one. More pages of a message already counted add nothing, but can turn a partial into a complete. |
| Distinct keys recovered | A key they do not hold. Applying a known key never counts. |
| Ciphertext-only solves | A key recovered from the ciphertext alone, with text read. |

Their `PROGRESS.md` defines these and `docs/message-audit.csv` lists every counted message. Partial
readings and well-documented failures are worth recording here too, but a likely partial is the owner's
choice to make before the work, not a surprise after it.

## Standing rules

- Agents open pull requests; the repository owner merges them. Work on a branch from current
  `origin/main`. Open an upstream pull request or issue only when the owner asks.
- Never commit images from DECODE, the British Library, or any source without redistribution permission.
  DECODE downloads stay in `decode-private/`. Our own transcriptions may be published with a provenance
  note.
- Never email archives, libraries or list maintainers.
- Say what was checked and what was not, and keep "excluded", "searched and empty" and "could not reach"
  apart. A claim about a source rests on the items you opened: say how many. Use absolute dates
  ("18 Dec 2026").
- If a model or its safety filter refuses a step, stop that step and tell the owner. Do not reword the
  request to get it through. (A refused review can go to the other reviewer; say so in the README.)
- When these instructions turn out to be wrong or a run teaches something general, fix this file in the
  same pull request. Correct or replace a rule rather than adding a second one beside it.

## Choosing a target

Most wasted runs here attacked something already read or claimed, or something that could never reach the
bar. Work through these in order, before transcribing anything.

1. **Is it open?** Run the check on the catalogue number and on the narrowest identifying term:

       python3 tools/check_open.py <catalogue_id> "<full shelfmark or dispatch number>"

   It searches upstream's current `main`, their pull requests and issues, and this repo; it exits 2 if it
   could not finish. **`BLOCKED` means "read the hits", not "taken".** Bare numbers match by accident,
   and a common surname or a whole archive file returns hundreds of hits with the real one buried among
   them. Open every hit in `targets/` that carries the catalogue number, and every pull request, claim
   issue or `research/leads.json` reservation that names this document: one of those means somebody is on
   it, so tell the owner before going on. Without a catalogue number, use the DECODE record or shelfmark.
   Do not go by `catalogue.json`, which stays `open` long after a text is read.
2. **Has it been printed?** Follow `CONVENTIONS.md` section 3: the sender's standard edition, the
   calendars, the source list's comments, r/codes. Look at the page for a decipherment between the lines.
   Letters went out in several copies, some dated days apart, and the clerk's text may sit on any of them:
   compare every cipher letter in the volume from the same weeks before writing that none was found.
   A text somebody has already deciphered in full is `verified` here, never "Deciphered". Upstream,
   copying out the old decipherment counts for nothing; reading the cipher with its key can count as a
   message, and rebuilding a lost key from the decipherment can count as a key.
3. **What is the ceiling?** Look at the images and at how similar texts have done:
   - *Results so far.* `outcome.texts[].read_share` in upstream's `targets/*/profile.json`, for the same
     cipher system, hand or archive series. If none has reached 85%, assume this one will not either
     unless you can name what is different about it.
   - *Damage.* Missing groups, a binding fold, and copying or reception errors are holes that no skill
     removes. One wrong letter costs a whole word, so 9% wrong letters loses about half the words. In a
     transposition one lost stretch breaks every line.
   - *Legibility.* Judge it on a crop of the actual page, not the catalogue entry. Printed text and clear
     multi-digit groups do best. Pigpen and dot-sensitive signs rarely reach 95% without a person's
     check, because every doubted sign is a hole.
4. **What is the way in?** Nearly every reading here came from outside help: a surviving key, a clear
   draft, a gloss, a printed edition, a key recovered from a sibling, or word breaks plus a period
   lexicon. Check DECODE and upstream for keys used by the same people in the same years.
5. **Tell the owner before starting**, in a few lines: what it is, the way in, similar texts' best and
   median scores, the likely ceiling, which upstream figure it would move, and what would make you stop.
6. **Pilot one page** of a series, all the way to a word count, before batching the rest. If the error
   rate puts the goal out of reach, stop and report.

**Going back to an old target.** Before more work, and always before asking a person to check signs, look
the letter up in upstream's `docs/message-audit.csv` and `targets/*/profile.json`. If it is already
complete there, say so first: more work moves nothing.

## Reading a text

### Every text

1. **Transcribe blind.** At least two independent agents get only the page image: no key, no decode, no
   candidate reading. A third settles the lines they disagree on. Large, full-contrast crops of about
   eight signs work well; a crop of one sign alone, without neighbours for scale, does not. Decide
   awkward cases *before* reading:
   - *A second handwritten copy:* say which copy is counted. The other may show that a reader misread the
     counted one, but it does not repair what the counted copy has wrong.
   - *Two receptions of one radio message:* each is a witness to the same transmission; a relay or typed
     copy of one reception is not. The headline count uses one reception. Upstream has accepted, in one
     series, a clear letter from an independent reception replacing a wrong one inside a word whose other
     letters stand (`targets/chicherin1919no1499/NOTES.md`). If that would change the result, list each
     replacement and ask the owner which count to use.
   - *Marginal additions:* put them on their own row and move them only on the evidence of a mark in the
     ink. Otherwise the displaced words are holes too.
   - *Words split across pages:* transcribe the other half separately. A digit lost in the fold makes the
     word a hole.
2. **Freeze before decoding.** `transcription.txt` holds the majority reading with every alternative after
   `/`; its SHA-256 goes in `verify.py`. Never edit it afterwards: departures go in `edits.tsv`. Keep a
   list of doubted signs as you go; upstream asks for it and it is hard to rebuild later.
3. **Count once**, by `CONVENTIONS.md` section 7. Words resting on a second reading of a sign are probable
   and count as holes; only a person's blind call moves them (`tools/sign_check.py`).
4. **Search for the text again** once you can read some of it: distinctive phrases, in archive.org and
   Google Books full text and in the printed documents of the period. Record what was searched, and
   whether the print was used to choose any reading.
5. **Write the reading** as sentences in the original language, every hole marked, with an English
   translation carrying the same holes. Keep the raw key output in a separate file.

### With a surviving key

`cipherkit/keyread.py` checks this mechanically. Call `keyread.main(here, sha, probable=True)`, and do not
copy a `verify.py` from before 18 Dec 2026, which lacks `probable`.

- Apply the key unchanged. In `edits.tsv`, `alt` is a blind reader's alternative, `slip` is one digit
  changed at the same length, and `person` is an alternative settled by a person's blind check. Unread
  (`?`) and unkeyed groups stay holes.
- Key corrections go in `key-corrections.tsv` with the evidence from every occurrence. Give the count
  without them as well.
- Mark `words.txt`: `?` hole, `~` slip, `^` probable. Leave an odd spelling unmarked only if the writer
  uses it elsewhere or period print has it. `verify.py --write` creates `decryption.txt` and
  `counts.json`; without the flag it checks them.
- A slip is the writer's only if the image shows the wrong digit. If a blind reader sees the wanted digit,
  it was a misreading. If reviewers disagree on the digit, mark the word `?` and give the other total in
  the README. Upstream's reviewers may count every slip as a hole, so a page that clears the bar only with
  its slips can be recorded there as read in part.

### From the ciphertext alone

- Run the same attack on a matched synthetic text first (`cipherkit.controls.matched_control`), with the
  target's length, symbol count and damage. If it fails there, stop and look for more text or a key.
- For homophonic letters use `cipherkit.solve`. On clean controls it reads most texts at five signs per
  symbol, about half at four and few at three. A few syllable or word signs do not stop it (Cocquet 1616).
- For letters and syllables use `cipherkit.solve_syllabic`, with both ways of cutting words. It reads the
  Mendoza letters of 1580 from the signs alone. Transcribe a mark that recurs over many signs as a sign of its own:
  that is what made the difference there.
- A control that solves does not clear the solver. Cocquet's controls came out 95% right while the same
  program got nothing from the letter; `cipherkit.solve` read most of it from the same transcription.
  Try a second scorer before closing a target, and check that the key does not change part way through:
  Boreel 1653 switches alphabets.
- Try the column orders and keys already recovered for the same correspondents before searching for a new
  one.
- A reading needs connected sentences and a score well clear of shuffled controls. Scattered words that
  look right turn up in noise.
- Report a failure with its control beside it, and list what was not tried.

## Review

Required when a pull request adds or changes a transcription, key, reading, translation or word count.
For anything else (status, documentation, tooling, site layout) skip it: run the tests and open the PR.

A second model works read-only on the folder and the page images. Overclaiming is the main failure, and
models miss it in their own work. Ask it to recount words from the files, flag non-words and missing
letters, check every edit, blind-read about 12 groups before opening the transcription, compare the
translation, and list README claims the files do not support. One review is enough unless the result is
within two words of the bar; then use two models.

    agy -p "<prompt>" --sandbox --add-dir <image folder> < /dev/null    # no --mode flag: it blocks the shell
    codex exec --sandbox read-only "<prompt>" < /dev/null               # has often refused cipher work

Weigh each finding. Apply the ones that change a count before the PR, look at the image yourself before
repeating what a reviewer says it saw, and leave out trivially true ones. The README says who reviewed
and what changed.

## Reporting to the owner

Lead with the outcome: what the text says, the count against the bar, and what it moves upstream. Give
one count. If the owner has settled a question, use the answer and do not add a figure for ignoring it.
Say plainly when a result is a partial that cannot improve, and what new evidence would change that.

## Shipping

**Here.** A target folder has a `README.md`, the frozen transcription, the key, and a `verify.py` or
`decode.py` with a line in `.github/workflows/ci.yml`. Update `TARGETS.md`, the root `README.md` and
`docs/_build_site.py`: an index row (a "Verified" one goes in the second table) and the legend counts,
plus a reading page when there is enough connected text to read side by side. Failed attempts get a
folder or a `TARGETS.md` row too. Then:

    uv run python docs/_build_site.py && uv run pytest -q    # build first: the tests read docs/index.html

Commit the rebuilt `docs/`; CI fails if it is stale.

If the reading is meant for upstream, build their folder and run their checkers (below) *before* opening
the pull request here, so that both places publish the same count.

**Upstream, when the owner asks.** Start from their current `origin/main` and reread `CONTRIBUTING.md` and
the pull request template; the rules change often. One key has one folder: a message in a key they hold is
added to that folder. Follow a recently accepted target for the layout; `NOTES.md` needs
`## Transcription doubts`, `## Remaining gaps` with a blocker for each, and `## Escalation`.

- Run `docs/_check_profile.py`, `docs/_check_writeup.py` and `docs/_check_reading.py` on the folder. Paste
  the real last line of the third, and never repunctuate to improve it.
- Since 1 January 2027 they call a text read at 75% of its words and read in part at 40%, both only if it
  forms sentences. Under 40%, or without sentences, it goes in as "decoded, not read", uncounted. A gap
  that can still be worked may stay open in a partial, with its next step written down.
- Leave `catalogue.json`, `research/leads.json`, generated site files and `reading_review` alone. To get an
  already-solved entry off their open list, file an issue.
- Every push emails the maintainers: finish first, and answer a review in one push. Afterwards link the
  pull request from the README here and carry over any change to the count.

## Tools and environment

Python 3.12, `uv`, `gh`, and a model that can view images. Pillow is the only runtime dependency.

    uv sync --frozen
    uv run python -m cipherkit.corpora fetch fr           # or `all`; cached in corpora/ (gitignored)
    python3 tools/decode.py meta R4736                    # DECODE metadata; no login
    python3 tools/decode.py fetch R4736                   # saves into decode-private/R4736/
    uv run python -m cipherkit.transcribe layout page.jpg -o page.layout.json
    uv run python -m cipherkit.transcribe strips page.layout.json -o strips/ --tiles 3 --scale 2.5 --trim
    uv run python -m cipherkit.transcribe disputed page.layout.json cmp.json -o disputed/ --scale 3
    python3 tools/sign_check.py --help                    # a person's blind check of doubted signs

- **Upstream checkout.** `check_open.py` expects `../cyphersolver`; from a worktree set `CYPHERSOLVER_REPO`.
  To create it: `git clone --filter=blob:none https://github.com/dbourdeau/cyphersolver.git`. Fetch, then
  read with `git show origin/main:<path>`; the working tree may be months old.
- **DECODE.** Restricted records exit 2 (run `tools/decode.py login`; never read the credentials file) or 4
  (the account lacks permission: look for the holding library's own viewer). Read the `meta` labels before
  trusting a "Key" attachment; many are modern worksheets or belong to another letter.
- **Fetching.** Plain HTTP works for archive.org, Gallica IIIF, BNE, PARES and Gutenberg. Use a browser only
  where a site blocks it (BHO, HathiTrust), then work locally. Never scrape `books.google.com` page views,
  which gets the IP blocked: use the Books API and archive.org scans.

| Symptom | Cause and workaround |
|---|---|
| DECODE image is a tiny "Insufficient permissions" PNG | The server returns HTTP 200 for denied files; `tools/decode.py` detects this (exit 4). |
| PARES TLS error | Incomplete certificate chain; curl works. Count pages in the viewer ("Ver Imágenes" is unreliable). |
| archive.org `_djvu.txt` 404 on a filename with spaces | Double-encode spaces as `%2520`. |
| `cipherkit.corpora fetch` `CERTIFICATE_VERIFY_FAILED` | uv's Python misses system certificates on some hosts; fetch with curl. |
| Period corpus is garbage | Fraktur OCR (Arneth) is unusable; check `describe(lang)` before trusting a model. |
| Archivio di Stato di Firenze (`cultura.gov.it`) times out | Sometimes blocked outside Italy; use an Italian exit (`FETCH_PROXY=socks5h://...` or `curl --socks5-hostname`; urllib ignores SOCKS). Native width is 1272 px. |
| `transcribe layout` finds no lines | Dark border or curled page; try `--crop auto --flatten --slabs 4`. |

## Public pages

Each page must stand on its own for a new reader, in plain historical prose, and state what is believed
now. Never narrate revisions or withdrawn claims ("previously read", "now corrected"). Keep that history in
audit files and Git, and replace an obsolete claim everywhere it appears.

Before publishing, read every sentence, including text printed from data files (`apparatus.json`,
`repairs.json`, `passages.json`, TSV notes, key `basis` strings, README sections). Cut or reword:

- **Protocol jargon:** "held-out", "frozen", "the 85% bar", "matched control", "holes", bare grade letters.
  Say what was done and what it showed ("tried on a printed letter, the method agreed at 84%").
- **Unprompted denials and repeated caveats:** "no claim of a first decipherment", "coverage is not verified
  accuracy". State each limit once.
- **Editor instructions:** "Mark restorations.", "Retain...".
- **Build and process traces:** "generated from", file names in prose, hash or verifier talk, agent names,
  "independently reviewed", pasted script output.
- **Personal vouching:** "that identification is mine". State the fact or mark it uncertain.

Shortening must not strengthen a claim: unread words stay unread and conjectures stay conjectures. Move a
note that future contributors need to an unprinted section of the folder README; do not delete it. Edit the
sources (`docs/_build_site.py`, `docs/_*.py`, `ottobon-1589/reading.html`), never the generated HTML, then
rebuild and look at the result.
