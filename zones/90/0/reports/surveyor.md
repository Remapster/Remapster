# Surveyor's report, 90/0 Pashhow Marshlands [S], r0

One trim, `marsh`: the open marsh. It has no rooms and no real floor over other floor. The cover passes: 99.7 % visible (97.0 % with the trim as it came).

## What changed against the original's trim

1. **The hill's ids.** The trim removed 0:471 and 0:472, the backdrop hill southeast of Hexmarsh in the original. In this zone those ids are two ground tiles people walk on, at H-5 and I-11, so the map had two square holes and the hill stayed. The hill here is 0:512 and 0:513 (same names, or_fld_3_m and or_fld_2_m). Both operations now name these, and the bank tile that stays is 0:8091.
2. **Trees.** Three kinds of broad-crowned tree and bush are dropped: `_or_w42_h`, `_or_w43_h`, `_or_w48_h`. They stood for most of the hidden floor. The game map draws no trees.

Gates, towers and fences stay.

## Floor no picture shows

Only the hill, 241 square map units, marked as not floor. The data says players reach it. It is a piece of its own, beyond the terrain edge.

## Wall lines

Previewed with the default settings: 542 lines, none crossing. No tracing setting is changed. One straight line west of Hexmarsh is a terrain seam (handoff `tile-step-hexmarsh`).

## Remarks and findings

None in this round.

## Unsure

- E-12: whether the fences close the way in the game. The data and the pictures say one can pass.
- H-4: the northern area is reached floor in the data, but the game map leaves it out. A door (`_2i4`, 249.5,164.5) stands in its way in; the 3D view does not show it, and I cannot tell when it opens.
- Whether the hill's foot can really be reached, as the data says.
