# How to transcribe

Each file `lines/R01.png` ... `lines/V19.png` is ONE line of cipher signs, cut into three strips stacked top to bottom
(left part, middle part, right part). Neighbouring strips overlap by about one or two signs: do not write a sign twice.
Tails of the line above show at the top edge and small raised figures of the line below show at the bottom edge: ignore them.

Write one token per sign, separated by spaces: `shape` or `shape^raised`.

**Raised figures.** Most signs carry a small figure above them, slightly to the right. It is one of
`1` a single straight upright stroke; `2` a flat wavy stroke, like a tilde; `3` a small 3; `4` a small 4 or cross-like 4 or small 9-like closed 4;
`5` a small s or lightning shape with a double bend. 1 against 5 is the easiest to confuse: look for the double bend.
If a sign has no raised figure, write the shape alone. Do not guess a figure that you cannot see.

**Shapes.** The names are in the picture `SIGNS.png` (they are only labels). Pairs that need care:
- `2` has a curved, hooked head like the figure 2 and a long low base; `z` has a flat straight top bar and an angular foot. Decide each one.
- `S` is large (as tall as 8, long curved base to the left); `5` is smaller, narrower and slanted.
- `6` has a tall thin stroke swept up to the right; `s` is a low circle with a flat bar to the right at its top; `0` is a small plain circle.
- `G` is a loop with a top stroke leaning to the right; `d` is a round body with its stem curling up to the left.
- `r` is a short hooked stem, like a small r or v on a stem; if its head is a closed or clearly curled loop write `rc`. `7` is a flat bar with a short leg.
- `T` is a tall upright with a flat bar to the right at its top, nothing else; `F` also has a bar across its middle and a loop at its foot.
- `t` is a short upright with a bar only on its right; `+` is a full cross.
- `Oslash` is an oval cut by one slanting stroke; `phi` an oval cut by a plain vertical stroke; `phix` the same with extra loops or a cross on the stem.
- `Z` is a long low dash with a small loop on it. `Y` is an 8 open at the top with a dash to the right.
- `h` is a tall 3 with a long stem; `3` is an ordinary 3.
- Barred signs: `g#`, `r#`, `n#`, `L`, `t#` (two t with a double bar), `0#` (barred circle), `b#` (W-like sign with a double bar), `ss` (long s with a barred foot). If you see
  a sign with a double bar and are not sure of its body, write `{r#/n#}` and so on.
- `W` is a b-like sign with a flagged or barred top; `w` is a small low box under a flat bar.
- `n` is a small two-legged sign like a Greek pi; `p` has a long stem; `9` a straight or slightly curved stem; `g` a 9 whose tail hooks to the left.
- `Q` is an upright beta-like sign; `a` a loop whose tail crosses itself like an x; `Qp` the same with a plain uncrossed tail; `Qu` with a small letter beside it.
- Large letters with something small raised beside them: write what you see, for example `D^n`, `D^e`, `R^0`, `M^0`, `V^0`, `T^m`, `L^r`, `B^1`, `F^e`, `G^1`.
- Figures of two digits that stand together are written digit by digit, like everything else.
- `del` a sign struck out or blotted over; `?` cannot be identified; `{a/b}` torn between two, the better one first.
- A shape that is not in the picture: write `new(short description)`.

Record shapes only. Do not try to work out what the signs mean, and do not make a sign fit a pattern you think you see.
Output format, one row per line: `R01: token token token ...`
