# Sign-by-sign brief

Each image in this folder (`L1_1.png`, `L1_2.png`, ... `L4_2.png`) is a sheet of enlarged cut-outs from four lines of an invented sign script. Every cut-out has an ID above it, such as `2.07` (line 2, seventh cut-out). `ids.txt` lists every ID in order. Do not try to decode anything, guess a language, or look anything up. Describe what is drawn in each cut-out.

A cut-out is centred on one sign. Parts of the neighbouring signs, or of the line above or below, may show at its edges: ignore them. Two cut-outs, `1.07a` and `1.07b`, overlap on purpose, because the ink of two or three signs runs together there: describe what each shows, and say in the note where you think one sign ends and the next begins.

## What to record for each ID

One line per ID, tab-separated: `ID`, `shape`, `dots`, `where`, `note`.

**shape.** Most signs are sides of a square, or a wedge.
- Square family: name the sides that are drawn, in the fixed order T (top), L (left), B (bottom), R (right). `LB` is an L shape. `BR` is a mirrored L (bottom and right). `TL` is a corner with top and left. `TR` is top and right. `LBR` is a U. `TLR` is open at the bottom. `TLB` is open at the right. `TBR` is open at the left. `TLBR` is a closed square.
- Wedge family, two strokes meeting in a point: `VD` point down (like V), `VU` point up, `VL` point at the left (like <), `VR` point at the right (like >).
- Anything else: `X(short description)`.
- If you cannot decide between two, give both with the likelier first: `{LB|LBR}`.
- If the cut-out shows no sign at all (a speck, a stray stroke), write `MARK`.

**dots.** The number of dots that belong to the sign: 0, 1, 2. If unsure, `{1|0}` with the likelier first. A thick knob at the end of a stroke is not a dot unless it stands clear of the stroke.

**where.** For each dot, where it sits, in plain words chosen from: `inside` (in the angle or opening of the sign), `above`, `below`, `left`, `right` (outside the sign on that side), and for a wedge also `between the arms`. Add `upper`, `lower`, `centre` if it helps: `inside, upper left`. Two dots: describe both, and say whether they stand side by side or one above the other. No dots: `-`.

**note.** Anything odd: faint, blotted, a stroke that may be a correction, a dot that may be a blot. Leave empty if nothing.

## Output

Write `signs.tsv` in the folder you are given, one line for every ID in `ids.txt`, in that order. Work only from the sheet images; look at each sheet as often as you need, and enlarge parts of a sheet if you want (crop and resize only). Go through every sheet twice.
