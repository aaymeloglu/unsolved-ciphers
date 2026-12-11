# Transcription brief

You are transcribing four lines of an invented sign script from a scan. Do not try to decode it, guess a language, or look anything up. Describe what is drawn, sign by sign.

## Images

- `overview.png`: the whole strip, small, for orientation only. Four lines, R1 (top) to R4 (bottom). Read left to right.
- `S1.png` ... `S5.png`: the strip at twice its size, cut into five pieces from left to right. Neighbouring pieces overlap by about a fifth of their width, so the signs at the right edge of one piece appear again at the left edge of the next. A sign cut by the edge of a piece should be read in the neighbouring piece.

Read every piece with the Read tool. Look again at any piece as often as you need.

## Notation

Most signs are built from straight strokes that are sides of a square, or are a wedge, and many carry one or two dots.

Square family: name the sides that are drawn, in the fixed order T (top), L (left), B (bottom), R (right).
- `LB` is an L shape (left and bottom). `BR` is a mirrored L (bottom and right). `TL` is a corner with top and left. `TR` is top and right.
- `LBR` is a U (open at the top). `TLR` is open at the bottom. `TLB` is open at the right. `TBR` is open at the left.
- `TLBR` is a closed square.

Wedge family: two strokes that meet in a point.
- `VD` point down (like V). `VU` point up. `VL` point at the left (like <). `VR` point at the right (like >).

Dots: add `.0`, `.1` or `.2` for the number of dots that belong to the sign. Example: `LB.1`, `VD.0`, `TLBR.0`.

Anything that fits none of these: write `X(short description)`, for example `X(like a capital A with a dot)`.

If you cannot decide between two readings, write both with the likelier first: `{LB.1|LB.0}`. Use this whenever you are in real doubt, and only then.

## Output

Write one file, `transcription.txt`, in the folder you are given, with exactly four lines:

```
R1: sign sign sign / sign sign / ...
R2: ...
R3: ...
R4: ...
```

A single space between signs, ` / ` between words (a word gap is a clearly wider space). Each line is the whole line across all five pieces, with the overlaps counted once. After the four lines you may add a `NOTES:` section in plain words about anything odd (a blot, a sign you could not classify, a doubtful word gap).

Work only from the images. Do not read any other file in or near this folder.
