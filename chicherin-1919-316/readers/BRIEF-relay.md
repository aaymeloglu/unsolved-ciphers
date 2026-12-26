# Transcription brief: typed telegraph relay (two pages)

Two pages of a 1919 Polish military telegram printed by a Hughes telegraph on paper tape pasted on forms.
The text is mostly cipher: groups of five letters that mean nothing. Copy exactly what is printed; do not
correct anything, do not try to make words. **Only open files inside this folder.** No web, no analysis.

- `t-032.png`, `t-033.png`: the two pages whole.
- `t032-bandNN.png`, `t033-bandNN.png`: overlapping horizontal bands of each page at full resolution, top
  to bottom. Read from these; neighbouring bands repeat a line or two.

The typeface prints l as a tall `L`-like letter, and n and h, and g and q, can look alike; look closely.
Some letters carry stray strokes or accents from the tape; ignore those. Gaps on the tape between groups
are just spacing unless the tape visibly shows dots or dashes; copy dots and dashes.

Start at the line beginning `oxe de ptg - nr 316` on page 32 and stop after `stop` at the end of the
message on page 33 (`... kapr lenart stop`). One row per printed tape line, in order.

Write `pass.json` in this folder: `{"rows": [{"line": "t032-01", "tokens": "..."}, ...]}`; lower case,
tokens separated by single spaces exactly where the print separates them (if two groups are printed
run together, write them run together); a letter you cannot read is `?`; give a real second possibility
by repeating the whole token after a slash (`liodx/lioax`), sparingly.
Final message: two sentences on what was hard. Nothing else.
