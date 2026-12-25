# Decorator report, 42/2, r0

`decor.svg` and `labels.json` are unchanged from the copy of the original (26/2). There were no remarks and no findings.

## The places that differ

- 1, gone ground (I-6): a sliver of 1 to 2 px in the walkable floor. The texture and the 3D view show plain cave floor, so nothing is drawn.
- 2 to 5, gone exits: no exit labels or arrows. The cartographer closed the tunnel ends.

## Checked

- Looked at the preview of the whole map, and at closer crops of the drawn parts, beside the game map. The water, boulder and altar are there.
- `svgq labels`: both labels clear. `decor-check`: OK.
- `svgq leaders`: 1 of 2 not OK. The leader of Breakaway Bridge crosses three walls. It is the original's, so it stays.

## Unsure

- This game map prints no place names. The two labels, and the "printed at" in their notes, come from the original. Their source could not be checked here.
- If the leader is to keep to N-11, it should change on the original too.
