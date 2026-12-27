# Periqia, map 56/1: report of round r0

There were no findings and no remarks.

## What I drew

- **Tunnels and hall walls**: natural walls round one floor piece. I took them from the edge of the walkable floor, not from the traced lines, because several traced lines cut across corners. Nooks under about 1.5 yalm are smoothed away. `svgq diff --traced` finds a drawn line along 98 % of the traced length.
- **Rock pillars**: all the groups of three where tunnels meet, though the game map leaves them out. The small ones are about 14 square yalms, over the limit of 9 in W-08.
- **Decks**: nine, on `floor-L1`, with built edges, open at the four flights of stairs.
- **Passages**: four, open, each with a short way beyond in `context`.

## Moved or left out on purpose

- The flared ends of the data at the three rock doorways; the walls run straight through, 12 px apart.
- The cells under the decks, the gates, hoist beams, crates and posts.
- A small bump of the rock wall behind the deck in the south hall, moved 2 px south so that the two lines stay apart.

## Unsure

- Whether the editors want the pillars and the two loose rocks in the south hall, as the game map shows neither. The smaller rock is right at the limit of 9 square yalms.
- The five decks without stairs: the surveyor counts them as floor people reach, but I saw no way up.
- The way beyond the passage at (896, 1216) is a straight piece; the data opens into a hall of map 3 after about 6 px.

## Checks

`lint` and `reach` are clean. `doors` names the three rock doorways, whose side walls stand in the door's box beside the opening. `drops` lists 23 short pieces: door leaves, crates, posts and the heads of stairs, none of which needs a line.
