# Value-Free Geometric Sign Guide (for Blind Transcription)

Transcribe ONLY the geometric shapes you see in the ink. Do NOT attempt to decode or guess plaintext words.

## 1. Box / Corner Signs (cell shape + interior dot count: 0, 1, or 2)

Every box/corner sign is named `<SIDES><DOTS>`, where `<SIDES>` lists which outer walls are drawn (`T`=top, `B`=bottom, `L`=left, `R`=right, `BOX`=all four walls), and `<DOTS>` is `0`, `1`, or `2` (the number of ink dots inside the sign):

- `TL0`, `TL1`, `TL2` — top + left walls (inverted-L / gamma shape `┌`)
- `TLB0`, `TLB1`, `TLB2` — top + left + bottom walls (open right, C-shape `⊏`)
- `LB0`, `LB1`, `LB2` — left + bottom walls (L-shape `└`)
- `LTR0`, `LTR1`, `LTR2` — left + top + right walls (open bottom, arch/n-shape `⊓`)
- `BOX0`, `BOX1`, `BOX2` — all four walls closed (square `□`)
- `LBR0`, `LBR1`, `LBR2` — left + bottom + right walls (open top, U-shape `⊔`)
- `TR0`, `TR1` — top + right walls (7-shape `┐`)
- `TRB0`, `TRB1` — top + right + bottom walls (open left, reversed-C `⊐`)
- `RB0`, `RB1` — right + bottom walls (J-shape `┘`)

**CRITICAL Dot-Inspection Rules (read carefully!):**
1. **Look very closely inside EVERY shape for tiny/faint ink dots!**
   - In `LTR1` (`⊓` with 1 dot), the clerk frequently places a small dot **low between the two legs** near the baseline. Do NOT miss low dots in `⊓`!
   - In `RB1` (`┘` with 1 dot), `TRB1` (`⊐` with 1 dot), `TLB1` (`⊏` with 1 dot), and `LB1` (`└` with 1 dot), a single ink dot can be quite small and light — inspect the interior pocket carefully before calling `0`.
   - In `2`-dot signs (`TL2`, `TLB2`, `LB2`, `LTR2`, `BOX2`, `LBR2`), the two dots may be arranged **vertically (`:`)**, **horizontally side-by-side (`..`)** (very common in `TLB2` and `LB2`!), or diagonally. Look very closely inside `⊏` (`TLB2`) for two small side-by-side dots (`..`) — do not conflate them with a single dot (`TLB1`) or a bar (`N_E`)!
2. **DOTS vs FULL BISECTING BARS (critical geometric distinction!):**
   - **Inside `□`:** A single ink dot or short pen-flick floating inside `□` (NOT connecting wall-to-wall) is **`BOX1`**, NEVER `N_BOX_H` or `N_BOX_D`. Two dots stacked vertically inside `□` is **`BOX2`**, NEVER `N_BOX_V`. Use `N_BOX_H`, `N_BOX_V`, or `N_BOX_D` ONLY when an unmistakable continuous solid line spans wall-to-wall across the box.
   - **Inside `⊏` (`TLB1`/`TLB2` vs `N_E`):** Use `N_E` ONLY when a full-length horizontal middle arm (matching the length and thickness of the top and bottom arms) is clearly fused to the left wall. A floating dot, short stub, or two horizontal dots (`..`) inside `⊏` is `TLB1` or `TLB2`, NOT `N_E`.
   - **Inside `⊓` (`LTR1` vs `N_A`):** Use `N_A` ONLY when a continuous solid horizontal crossbar connects the left leg all the way to the right leg. A detached dot or tiny speck between the legs (especially low near the baseline) is `LTR1`, NOT `N_A`.
3. **Uncertainty:** Never guess from context. Only if genuinely uncertain between two shapes or dot counts after close inspection, write `{CODE1/CODE2}` with your visually best reading FIRST.

## 2. Barred / Bisected / Stemmed Box Signs (`N_` prefix)

Signs with a full interior dividing bar, double leg, extending stem, or T/cross shape:
- `N_M` — arch with vertical middle bar (`⊓` + middle vertical = M-shape)
- `N_W` — U-shape with vertical middle bar (`⊔` + middle vertical = W-shape)
- `N_E` — C-shape with full horizontal middle bar (`⊏` + middle horizontal = E-shape; distinct from a floating dot in `TLB1`)
- `N_REV_E` — reversed-C with full horizontal middle bar (`⊐` + middle horizontal = reversed E)
- `N_A` — arch with full horizontal middle bar (`⊓` + middle horizontal = A-shape)
- `N_H` — U-shape with full horizontal middle bar (`⊔` + middle horizontal = H/chair-shape)
- `N_BOX_V` — closed box bisected wall-to-wall by a solid vertical line (`◫`)
- `N_BOX_H` — closed box bisected wall-to-wall by a solid horizontal line (`⊟`)
- `N_BOX_D` — closed box bisected corner-to-corner by a full diagonal line
- `N_BOX_PLUS` — closed box with a full interior cross (`⊞`)
- `N_F` — `┌` with a horizontal middle bar (F-shape; often has a tiny ink dot below its middle bar — still `N_F`)
- `N_REV_F` — `┐` with a horizontal middle bar (reversed F-shape)
- `N_TLB_V` — `⊏` with a vertical interior bar
- `N_TRB_V` — `⊐` with a vertical interior bar
- `N_TL_V` — `┌` with an extra vertical leg beside the left wall (double-stemmed `┌`)
- `N_TR_V` — `┐` with an extra vertical leg beside the right wall (double-stemmed `┐`)
- `N_LB_V` — `└` with an extra vertical leg
- `N_RB_V` — `┘` with an extra vertical leg
- `N_LB_H` — `└` with an extra horizontal middle bar
- `N_RB_H` — `┘` with an extra horizontal middle bar
- `N_B` — closed box with a tall ascending stem on the LEFT (`b`-shape)
- `N_D` — closed box with a tall ascending stem on the RIGHT (`d`-shape)
- `N_P` — closed box with a descending stem on the LEFT (`p`-shape)
- `N_Q` — closed box with a descending stem on the RIGHT (`q`-shape)
- `N_T` — T-shape (`⊤`)
- `N_INVT` — inverted T (`⊥`)
- `N_LT` — `⊢`
- `N_RT` — `⊣`
- `N_DOUBLE_CROSS` — vertical stem with two horizontal crossbars (`‡`)
- `N_DASH` — horizontal dash (`−`)
- `N_PIPE` — vertical stroke (`|`)

## 3. Non-Box Special Symbols or Numerals (`S_` prefix)

If you see a non-box symbol (circle, triangle, heart, arrow, crescent, star, cross, or ordinary Arabic digits standing inside a cipher run), record it as:
- `S_CIRC_DOT` (circle with center dot `⊙`)
- `S_CIRC_CROSS` (circle with cross `⊕`)
- `S_CIRC_VERT` (circle with vertical stroke `Φ`)
- `S_CIRC_HORIZ` (circle with horizontal stroke `⊖`)
- `S_NUM_<digits>` (ordinary Arabic digits inside a cipher run, e.g. `S_NUM_98`)
- `S_OTHER(<brief visual description>)` for anything else.

## 4. The sheets

Each sheet has up to four rows. A row is one enlarged stretch of one manuscript line, labelled `L02 3/7` (line L02, stretch 3 of 7).
Neighbouring stretches of a line overlap by about one sign, so a sign cut at the right edge of one row is whole at the left of the next. Write each sign once.
Bits of the lines above and below can show at the top and bottom of a row; ignore them.

## Output

A text file, one row of text per stretch, in this form, with `|` nowhere else:

L02 3/7 | BOX0 TL2 RB1 ...

Give a sign to the row where it is whole; if it is whole in both, only to the first. A sign that is whole in neither goes to the first row. Write ordinary handwriting as [CLEAR]. Write `?` for a sign too damaged to name.
