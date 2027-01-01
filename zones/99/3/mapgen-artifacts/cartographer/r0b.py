import json
json.dump([{"id":"F002","reply":"fixed","text":"Set data-covered=\"no\" on floor-2 (F-9) and floor-5 (H-11). In the preview the sides of both ways now go on solid from the walls and fade out with the floor, as the game map has them. Their shape is unchanged, 32 px each, so F001 stays fixed.","changed":["floor-2","floor-5"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report, map 99/3, regeneration ticket of 2026-12-31, round r0

## Remarks and findings

- ticket-2026-12-31 and F002, done: the floor past the passages to 99/2 (`floor-2`, F-9) and 99/4 (`floor-5`, H-11) is now set to `data-covered="no"`. In the preview the sides of both ways go on solid from the walls and fade out, as on the game map. Before, they were dashed.
- F001 stays fixed: both ways keep their length of 32 px.

## Left as it was

- Everything else in the drawing, with the changes from master. The composed map differs from the one before only at the sides of these two ways.
- The two rubble pillars in the hall, at (1055, 1127) and (995, 1184), which the game has here and not in the original. The game map does not draw them.
- The four thin posts round the pool and its low rim have no line of their own, as in the original.

## Handoff

- `passage-sides` said that the sides are dashed; it now says that they are solid on purpose. The other entries still hold.

## Unsure

- E-02 asks for dashed sides where rock lies over a way, and a stone vault lies over both. The ticket goes before it, and the walls of the same corridors are solid under the same vault.
- I could not compare with the drawings of 151/3 and 99/4, which are not in my folder; that they have solid sides is from the ticket and F002.
- The floor past the passage to 99/4 is a shade darker than the floor before it, with a faint edge at about x 1025. It was so before this round, and I left it.
- If the editors want only what the game map shows, the two pillars and their holes in `floor-3` have to go.
''')
