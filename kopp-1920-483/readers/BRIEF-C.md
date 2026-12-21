# Blind transcription brief: radiogram, folio 880

You are an independent reader transcribing a handwritten 1920 Polish radio intercept. The body is
a cipher: groups of five Latin letters with no meaning you can rely on. Read the letters by shape only.
Do not try to make the groups into words; any guess driven by sense spoils the transcription.

**Only open files inside this folder** (`./`).
Do not open other folders, search the web, or look for other copies or decipherments of this message.
Do not read the other reader's output file if you see one.

## Files

- `lines/f880-L04.png` ... `lines/f880-L22.png`: each written line whole, reduced.
- `strips/f880-LNN-t1.png`, `strips/f880-LNN-t2.png`: the left and right halves of each line at full
  scan resolution (they overlap by about 15%, so a group near the middle can appear in both).
- `img/f880.jpg`: the full page (4080 x 6334), if you need more context; crop it yourself if useful.
- `calib/`: clear text in the same operator's hand, for learning the letterforms (below).

## Learn the hand first (clear text, same writer)

- `calib/header_L01.png` .. `header_L03.png` read:
  `berlin nr 110 w 121 15/11 - volkskommissar des auswärtigen tschitscherin moskau - funkspruch nummer 483 vom 13 november 1920 salambo`
- `calib/f881_english.jpg` reads (the words given here are certain; the rest is left to you):
  `berlin nr 111 w 15 15/11 - louise bryant care ... foreign office moscow ... requests comprehensive story military situation crimea ...`
  and then `berlin nr 112 w 138 15/11 - volkskommissar des auswärtigen tschitscherin moskau -`.

Notice in particular: the writer puts a hook or breve over `u` (as in *funkspruch*, *nummer*, *moskau*,
*requests*, *situation*) to tell it from `n`; how `c` is made (in *care*, *crimea*, *office*); and how
`a`, `o`, `e`, `s`, `r`, `x`, `v`, `w`, `n`, `m` differ. Write a hooked `u` as plain `u`.

## What to transcribe

Lines 4 to 22. Line 4 begins with a few clear words before the groups start; copy those clear words as
written, then the groups. The last line ends with a number; copy it.

Write each group exactly as you see it, even if it has four or six letters, and even if a group is
written twice in a row. Do not drop, merge, or "fix" anything.

- Lower-case letters, groups separated by single spaces.
- If a letter could be one of two shapes, give your first reading, then the whole group again with your
  second reading after `/`, with no spaces: `kloer/kleer`. Use this only for genuine doubt, not for
  every letter.
- If a letter cannot be read at all, write `?` in its place inside the group: `kl?er`.

## Output

Write JSON to `pass_<YOUR_LETTER>.json` in this folder (your letter is given in your task) in this form:

    {"reader": "<letter>", "rows": [{"line": 4, "tokens": "word word group group ..."}, ..., {"line": 22, "tokens": "..."}],
     "notes": "anything about letterforms or places you were unsure of"}

Then reply with a short summary: number of groups per line, total groups, and the places you doubted.

## Before you start: four letters that are easy to confuse in this hand

Earlier readings of this page disagreed most often over these pairs. Settle each from the clear header
(`calib/header_L01.png` .. `header_L03.png`) before reading any group, and write in your notes what tells
them apart in this hand:

- **k and h**: *volkskommissar* has three k, *moskau* one; *tschitscherin* has two h.
- **o and v**, especially as the last letter of a word or group, where the exit stroke can look like a v:
  *salambo* and *vom* end or contain o; *volkskommissar*, *vom* and *november* have v.
- **a and r**, **c and e**, **m and n**: all occur in the header (*salambo*, *tschitscherin*, *nummer*, *november*).

Then read every group letter by letter against those models. Use `first/second` only for real doubt.
