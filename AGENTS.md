# Repository instructions

Work here is done by LLM agents (Claude Code, Codex, Gemini) with a person checking it. Everything
needed to reproduce or add a reading lives in this repo:

- `CONVENTIONS.md`: evidence grades (`H/C/S/M/I`), matched controls, printed-edition checks,
  absolute dates, and section 7's exact word-counting rules and 95% bar.
- `TARGETS.md`: status and next step for every target touched (`CATALOGUE.md` section 5 holds the
  DECODE/BNE/PARES lead queue; refresh what Cyphersolver has read of it with
  `catalogue/upstream_status.py` before choosing from it).
- `cipherkit/README.md`: shared solver, corpus, transcription, and key-verification package.

Every reading here came from external leverage (a surviving key, a clear draft, a contemporary
gloss, a printed edition, or word boundaries plus a period lexicon), not blind cryptanalysis of a
short nomenclator. Most wasted runs came from attacking already-solved or already-claimed items,
bad image access, or solvers run without controls.

## Before you pick or start a target

1. **Prove it is open first (`tools/check_open.py`).** Before proposing or starting any target, run:

       python3 tools/check_open.py <catalogue_id> <surname> "<shelfmark>"

   It fetches `dbourdeau/cyphersolver` `origin/main` and checks `catalogue.json`,
   `research/leads.json` (including reservations), `targets/`, `docs/people/`, `results.json`, live
   GitHub open and merged PRs and open issues (claims/reservations) on `dbourdeau/cyphersolver`,
   and this repo's `TARGETS.md` and open PRs. It fails closed (exit 2 if offline or unauthenticated;
   exit 1 on any hit). Never rely on `catalogue.json` alone: entries stay marked `open` long after
   a PR is opened or merged.
   Also check external prior art (`CONVENTIONS.md` section 3): printed editions on archive.org,
   state-paper calendars, source-list comment threads, r/codes, and Robert Pitt's repos. If the aim
   is a new Cyphersolver row, verify Cyphersolver does not already hold the same key (they keep one
   entry per key/system).
   **Repeat the upstream check on work already begun.** Before more work on a text in this repository,
   and always before asking a person to check signs, look up each letter in `docs/message-audit.csv`
   and `targets/*/profile.json` on Cyphersolver's current `origin/main`. Tell them first if it is
   already `complete` or `read` there, because more work then moves no count.
2. **Check 95%-bar feasibility before committing.** A complete read needs 95% of cipher words read
   verbatim (`N/20` holes; at most two holes under 40 words). Every writer slip and every
   AI-doubted sign (`alt`) counts as a hole. Single-letter pigpen or dot-sensitive ciphers rarely
   clear 95% verbatim without human sign review; prefer printed ciphertext or crisp multi-digit
   numeric nomenclators when aiming for a complete read.
   Inspect page images for an interlinear decipherment before transcribing: if one is present, the
   target is `verified` (not `deciphered`) and moves no Cyphersolver counts; tell the user before
   starting. Prefer right-hand pages and check the binding gutter for clipped line ends.
3. **Pilot one page before batching.** On a multi-letter or multi-page series, fully transcribe,
   decode, and ink-audit one representative page first to measure the writer's real error rate
   before running batch transcription on the rest.
4. **Find a key or crib before running solvers.** Check DECODE keys for the same correspondents and
   years, clear drafts, and glossed siblings. For ciphertext-only attacks, run
   `cipherkit.controls.matched_control` first: if the solver fails on a matched synthetic text,
   stop and find more text or a key (homophonic nomenclators under ~5 tokens/symbol did not fall to
   statistics here).

## Reading with a surviving key

The procedure enforced by `cipherkit/keyread.py` for keyed readings:

1. **Transcribe blind, twice, then adjudicate.** Give two independent agents only the page image
   (no key, no decode, no candidate reading); a third reads only disagreed lines. Note if a
   contemporary decipherment was visible on the page. Settle layout edge cases *before* reading:
   - *Second copy:* declare which copy is counted beforehand; use the witness only to spot reader
     misreadings, never to repair the counted copy.
   - *Marginal additions:* transcribe on their own row; place them only via an ink mark, otherwise
     record their hole cost beforehand (sense alone cannot move words).
   - *Split words across pages:* transcribe and freeze the completing half on the facing page
     separately; counts as read only if both readers agree on whole groups (a digit in the fold
     makes the word a hole).
2. **Freeze before decoding.** Majority first reading plus every alternative after `/` goes in
   `transcription.txt`; lock its SHA-256 in `verify.py`. Never edit `transcription.txt` afterwards.
3. **Apply the key unchanged.** Log departures in `edits.tsv`: `alt` (a blind reader's alternative)
   or `slip` (one digit changed, same length). Unread (`?`) and unkeyed groups stay holes. Put key
   corrections in `key-corrections.tsv` with evidence across all occurrences, and state the count
   without them.
4. **Segment words and verify mechanically.** Mark `words.txt` (`?` hole, `~` slip, `^` `alt`
   probable) per `CONVENTIONS.md` section 7 and run `keyread.main(here, sha, probable=True)` with
   `--write` (do not copy pre-18 Dec 2026 `verify.py` scripts that omit `probable`). Only leave an
   odd spelling unmarked if attested in the writer's other pages or period print; unattested
   singletons are holes (list borderline spellings and give the count without them).
5. **Cross-check and audit.** Compare against any independent transcription group by group. If it,
   or a blind reviewer reading the image before opening files, sees the wanted digit directly, it
   is a reader misreading rather than a cipher slip. Where reviewers disagree on a slip digit,
   count it as probable and report both totals beside the headline. Search archive.org and Google
   Books full text for printed editions and record what was checked.
6. **Run a different-model review** (below), apply count-changing fixes, then open the pull request
   with the folder, CI line, index row, and reading page together.
7. **Offer doubted places to a person** via `tools/sign_check.py` (every `alt`, plus slips when
   they hold a page over the bar). Only a person's blind call moves a doubtful sign to sure.

## Tools and environment

Requires Python 3.12, `uv`, Pillow (the only runtime dep), `gh`, and image-viewing capability. No
paid databases, OCR stacks, or archive visits are needed.

    uv sync --frozen
    uv run pytest -q
    uv run python -m cipherkit.corpora fetch fr           # or `all`; cached in corpora/ (gitignored)
    python3 tools/check_open.py <id> <name>               # mandatory pre-flight open check
    python3 tools/decode.py meta R4736                    # DECODE metadata; no login
    python3 tools/decode.py fetch R4736                   # saves into decode-private/R4736/
    uv run python -m cipherkit.transcribe layout page.jpg -o page.layout.json
    uv run python -m cipherkit.transcribe strips page.layout.json -o strips/ --tiles 3 --scale 2.5 --trim
    uv run python -m cipherkit.transcribe disputed page.layout.json cmp.json -o disputed/ --scale 3
    uv run python docs/_build_site.py                     # rebuild GitHub Pages index + readings

- **DECODE (`tools/decode.py`):** Public records fetch without login. Restricted records exit 2 (run
  `tools/decode.py login`, saved to `~/.config/decode/credentials`, never read directly) or exit 4
  (account lacks holding permission; look for the holding library's public viewer). Always inspect
  `meta` labels before trusting a "Key" attachment (many are modern worksheets or keys for other
  letters).
- **HTTP and browser:** Use plain HTTP for archive.org `_djvu.txt`, Gallica IIIF, BNE, PARES, and
  Gutenberg. Use a browser (Aside/Playwright) only to fetch behind 403/CAPTCHA (BHO, HathiTrust),
  then work locally. Never scrape `books.google.com` page views (captcha-walls the IP); use the
  Books API + archive.org scans.
- **Human sign check (`tools/sign_check.py`):** Builds a local crop page with no candidate readings
  (`build`) and scores pasted answers (`record` -> `human.tsv` consumed by `verify.py`). Only
  `same` settles a place. See `python3 tools/sign_check.py --help` for the exact box schema.
- **Different-model review (only for PRs that add or change a cipher reading):** Required when a PR
  adds or changes a transcription, key, reading, translation or word count. Skip it for everything
  else (status updates, documentation, catalogue lists, tooling, site layout): run the tests and CI
  checks and open the PR. For a reading, overclaiming is the main failure mode and
  models miss it in their own output. Run a second model read-only with shell access on the folder
  and page images, asking it to: recount words from the files, flag non-words or missing letters,
  check every edit, blind-read ~12 groups from the image before opening the transcription, compare
  clear text and translation with the image, and list unsupported README claims. Use two reviewing
  models if a result is within two words of 95%. Working headless invocations:

      codex exec --sandbox read-only "<prompt>" < /dev/null
      agy -p "<prompt>" --sandbox --add-dir <image folder> < /dev/null   # omit --mode (blocks shell)

  Apply every count-changing finding before the PR and note who found what in the README. Inspect
  the image yourself before adopting a reviewer's visual observation as fact.

## Shipping a target

- **Local PR:** Every target folder has `README.md`, frozen transcription, key, and a `decode.py`
  or `verify.py` added to `.github/workflows/ci.yml`. Update `TARGETS.md`, root `README.md`, and
  `docs/_build_site.py` (index row + legend counts, plus a reading page for read or read-in-part
  targets; `tests/test_site_index.py` enforces this), then run
  `uv run pytest -q && uv run python docs/_build_site.py`. Record failed attempts too.
- **Upstream Cyphersolver PR:** Only after the local PR merges and the repository owner asks. Start
  from current `origin/main`, reread their `CONTRIBUTING.md` and PR template, match counts to
  `CONVENTIONS.md` section 7, and follow an accepted target layout (`NOTES.md` with
  `## Transcription doubts`, `## Remaining gaps` with blocker words, `## Escalation`; `VERIFY.md`;
  `decode.py`; `profile.json`; `work/`). Run `docs/_check_profile.py`, `docs/_check_writeup.py`,
  and `docs/_check_reading.py` (paste the real last line of the third; never re-punctuate to game
  it). Leave their `catalogue.json`, `research/leads.json`, generated site files, and
  `reading_review` untouched. Link the upstream PR from the README here and sync any count changes.

## Network quirks

| Symptom | Cause and workaround |
|---|---|
| DECODE image is a tiny "Insufficient permissions" PNG | `filesrv` returns HTTP 200 for denied files; `tools/decode.py` detects this (exit 4). |
| British History Online CAPTCHA / HathiTrust 403 | Blocked to curl/WebFetch; fetch via browser. |
| PARES TLS error | Incomplete cert chain; curl works. Count pages in the viewer ("Ver Imágenes" is unreliable). |
| archive.org `_djvu.txt` 404 on spaced filename | Double-encode spaces as `%2520`. |
| `cipherkit.corpora.fetch` `CERTIFICATE_VERIFY_FAILED` | uv Python misses system certs on some hosts; fetch with curl. |
| Period corpus is garbage | Fraktur OCR (Arneth) is unusable; check `describe(lang)` before trusting a model. |
| Archivio di Stato di Firenze (`cultura.gov.it`) times out | Intermittently geo-blocked to Italian IPs; route via Italian VPN or WireGuard SOCKS proxy (`FETCH_PROXY=socks5h://...` or `curl --socks5-hostname`; urllib ignores SOCKS). Native width is 1272 px. |
| `transcribe layout` finds no lines | Dark border or curled page; try `--crop auto --flatten --slabs 4`. |

## House rules

- Agents open pull requests; the repository owner merges them.
- Never commit images from DECODE, the British Library, or any source without redistribution
  permission. Keep DECODE downloads in `decode-private/` (`tests/test_decode_tool.py` enforces
  this). Our own transcriptions may be published with a provenance note.
- Never email archives, libraries, or list maintainers from a research run.
- State what was checked and what was not (excluded vs empty vs unreachable), pair negative results
  with matched controls, and use absolute dates ("18 Dec 2026", never "yesterday").

### Public pages: current beliefs, written for a reader

Every public page must stand on its own for a new reader in plain historical prose. Never narrate
page revisions or withdrawn claims ("previously read", "now corrected", "earlier argument
withdrawn"); preserve research history in audit files and Git, and replace obsolete claims
everywhere (tables, notes, summaries, generated HTML).

Before publishing, audit every sentence on the page (and every data-file note printed onto a page:
`apparatus.json`, `repairs.json`, `passages.json`, TSV notes, key `basis` strings, printed README
sections) and cut or reword:

- **Protocol jargon:** "held-out", "frozen", "the 95% bar", "set beforehand", "matched control",
  bare grade letters, "forced", "lenient". State what was done and showed ("tried on a printed
  letter, the method agreed at 84%").
- **Unprompted denials and repeated caveats:** "coverage is not verified accuracy", "no claim of a
  first decipherment", "not a complete translation" under every passage. State each limit once.
- **Editor instructions:** "Mark restorations.", "Retain...", "no null is invented".
- **Build/process artifacts:** "generated from", file names in prose (`verify.py`, `key.json`),
  hash/verifier talk, "independently reviewed", agent names, image pixel sizes, pasted script
  output. Use reader-facing link labels ("Key and method"), not filenames.
- **Personal vouching:** "that identification is mine", "from my own knowledge". State the fact or
  mark it uncertain.

Shortening must not strengthen a claim: unread words stay unread and conjectures stay conjectures.
Move unchecked notes needed by future contributors to an unprinted section of the folder README
rather than deleting them. Always edit source generators (`docs/_build_site.py`, `docs/_*.py`,
`ottobon-1589/reading.html`), regenerate with `uv run python docs/_build_site.py`, inspect the
generated HTML, and run CI checks before publishing.
