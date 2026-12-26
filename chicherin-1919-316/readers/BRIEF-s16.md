# Blind transcription brief: station 16 radiogram sheets (two pages)

You are one of two independent readers transcribing a handwritten Polish radio intercept of December 1919.
The body is cipher: groups of five Latin letters that mean nothing you can rely on. Read the letters by
shape only. Do not try to make groups into words; a guess driven by sense spoils the transcription.

**Only open files inside this folder.** Do not open other folders, do not search the web, do not look for
other copies or decipherments. Do not read another reader's output.

## Files
- `lines/p118-*.png`, `lines/p119-*.png`: each written line whole, reduced. Page 118 comes first, then 119.
- `strips/<line>-t1.png`, `-t2.png`: the left and right halves of each cipher line at full scan resolution
  (they overlap slightly, so a group in the middle can appear in both). Read from these.
- Each strip also shows the tops of the next line's tall letters at its lower edge and the tails of the
  line above at its upper edge; ignore them.

## Learn the hand first (clear text, same writer)
- `lines/p118-h1.png`: `oxe de ptg -`
- `lines/p118-h2.png`: `nr 316 ntl w 21/12 6 la 30. Russian representative`
- `lines/p118-h3.png`: `Litwinoff Copenhagen - number .... - 24222 -`
- `lines/p118-h4.png`: `47675 prodolshenie tchetvertoe 47945 -`
- `lines/p119-f2.png`: `pse qsl -`    `lines/p119-f3.png`: `oxe de ptg kk`
Notice how this writer makes `u` against `n` (in Russian, number, Copenhagen, representative), and whether
a small ring, hook or breve sits over `u`; how `c`, `e`, `o`, `a` differ; `r`, `v`, `x`, `s`; `h`, `k`,
`l`, `b`, `t`. Write a marked `u` as plain `u`. Two dots over a pair of strokes are two `i`.

## What to transcribe
Lines `p118-L01` to `p118-L15` and `p119-L01` to `p119-L14`, in that order. Six groups to a full line
(p119-L01 has five). Line `p119-L14` mixes plain words and groups: copy everything on it as written.

## Output
Write one file, `pass.json`, in this folder:
`{"rows": [{"line": "p118-L01", "tokens": "abcde fghij ..."}, ...]}`
- lower case, groups separated by one space, in reading order;
- a letter you cannot read: `?`; a dot or dash the writer put in place of a letter: `.`;
- where a letter has a real second possibility, give the whole group again after a slash, most likely
  first: `esnes/esues`. Use this sparingly but honestly; at most three readings per group;
- keep punctuation the writer put between groups as its own token (`-`, `.`).
Count the letters of every group; if a group has four or six letters, look again, and if it really does,
write it as it stands.
Your final message: three or four sentences on the letter pairs you found hardest. Nothing else.
