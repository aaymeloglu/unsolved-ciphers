# Blind transcription brief: station 9 radiogram sheets (three pages)

You are one of two independent readers transcribing a handwritten Polish radio intercept of about 1919-20.
The body is cipher: groups of five Latin letters that mean nothing you can rely on. Read the letters by
shape only. Do not try to make groups into words; a guess driven by sense spoils the transcription.

**Only open files inside this folder.** Do not open other folders, do not search the web, do not look for
other copies or decipherments. Do not read another reader's output.

## Files
- `lines/p047-*.png`, `lines/p048-*.png`, `lines/p016-*.png`: each written line whole, reduced.
- `strips/<line>-t1.png`, `-t2.png`, `-t3.png`: the left, middle and right thirds of each cipher line at
  full scan resolution (they overlap slightly). Read from these. Each group sits in its own ruled box,
  nine boxes to a line.

## Learn the hand first (clear text, same writer)
- `lines/p047-h1.png`: `oxe de ptg - .....`
- `lines/p016-h1.png`: `oxe de ptg - rd rp - tchetvertoe`
- `lines/p048-f1.png`: `stop december twentiet 1919 number` and a figure
- `lines/p048-f2.png`: `tchitcherin stop nr 9 stop 8 stop 0325 stop Kutenplan stop`
- the end of `lines/p016-L05.png`: `stop nr 9 stop 8 stop 0315 stop Kutenplan`
Notice how this writer makes `u` against `n` (number, Kutenplan, twentiet), and the breve or bar he puts
over `u`; how `c`, `e`, `o`, `a` differ; `r`, `v`, `x`, `s`, `z`; `h`, `k`, `l`, `b`, `t`; `p`, `j`, `y`, `g`.
Write a marked `u` as plain `u`. Dots over strokes are `i`.

## What to transcribe
`p047-L01` to `p047-L09`, `p048-L01` to `p048-L08`, `p016-L01` to `p016-L05`, in that order. Lines
`p048-L08`, `p016-L01` and `p016-L05` also hold figures or plain words: copy everything as written.

## Output
Write one file, `pass.json`, in this folder:
`{"rows": [{"line": "p047-L01", "tokens": "..... abcde fghij ..."}, ...]}`
- lower case, one token per ruled box, separated by one space, in reading order;
- a letter you cannot read: `?`; a dot the writer put in place of a letter: `.` (a box holding only
  dots: write as many dots as you see);
- where a letter has a real second possibility, give the whole group again after a slash, most likely
  first: `noktt/nohtt`. Use this sparingly but honestly; at most three readings per group.
Count the letters of every group; if a group has four or six letters, look again, and if it really does,
write it as it stands.
Your final message: three or four sentences on the letter pairs you found hardest. Nothing else.
