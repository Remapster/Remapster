# Rolanberry Fields (110/0), cartographer

## Run of 2026-12-31, round r0
The ticket asks for the nation's banner, which is the decorator's. For me there were two new remarks and no findings.
- **partings-ledge-closed, done**: ledge-tf6445 goes on from (580, 1297) by (574, 1296) and (570, 1292) to the west wall at (565, 1289). It has no gap now. The height map shows the steep strip without a break, and the stops data has the whole ledge as a drop out of the basin. This replaces the fix of F001 below. The decorator is told that a red arrow belongs there.
- **crystal-chain-walls, done with other ids**: the four middle lines are wall-13 to wall-16, from north to south. compose refuses the ids chain-wall-1 to chain-wall-4. Ends in or at rock stop on the wall line.
- **Other ledge gaps**: W-05 is newer than the last run, so I looked at every gap in the height map again. All are smooth ramps and stay open.
- Six points were added to walls and floor where the new lines meet them; nothing there moves by more than half a px.
- **Checks**: the floor is now three pieces: the fields, the basin of Fountain of Partings, and the ground behind wall-16 in K-10 and K-11. `reach` names the last two; both follow from the remarks. `lint` names 33 loose ends, all meant: three are the free ends of the ridges. `drops` lists 146; I did not go through them again.
- **Unsure**: whether people can get behind wall-16. The remark closes it; the reachable data counts it as reached, and the game map colours it as floor. I left its walls at full strength and ask an editor in the handoff.

The rest of this report is from the earlier runs. Where it says that the floor is one piece or that all 6 exits can be reached, the above counts.

## Run of 2026-12-27, round r0
The ticket asks that the sea goes on to the edge of the map, under its names. No findings and no feedback were open for me.
- **Coast ends**: the coast stopped 8 px short of the frame in the west and 34 px short in the south, so the sea had no clean end there. wall-9 and wall-12 now run to the edge of the canvas. The last piece in the south, from about (1314, 1910), is redrawn closer to the game map.
- **Coast line**: wall-9 to wall-12 are natural walls now (`rm-s-wall`), not the thin water edge: S-04 says the coast looks like a natural wall. The ticket did not ask for this.
- The sea itself and the names are the decorator's; the handoff says where the sea lies. I have not seen water-names.json: it is not in my folder.
- Nothing else is changed. All 6 exits can be reached, and a flood of the floor still gives one piece.
- **Unsure**: the game map fades the coast out just before the frame at both ends. The last 20 px or so in the west and 10 px in the south, and all that lies under the frame, are my continuation.

The rest of this report is from the run of 2026-12-23.

## Round r1
- **F001, fixed**: ledge-tf6445 ran from wall to wall and shut the way to Fountain of Partings and its exit. It now leaves a gap of about 16 px at the west wall, where the bank is grass.
- My r0 report said all 6 exits can be reached. That was wrong: I relied on `reach`, which says OK even with this way shut. I now flood the floor over the drawn lines myself: it is one piece.
- The only change in the brief is my own handoff, handed on.

## What I did
- **Outer edge**: follows the foot of the cliffs, taken from the slope of the height map and simplified. The traced lines had two or three lines side by side there; only the inner one is kept. Where a piece follows a traced line it has that line's id.
- **Four rock massifs** inside the fields are closed walls with no floor inside.
- **Ledges**: 19 lines along the rocky banks across the fields, most of them 5 to 8 yalms high. They match the lines on the game map. The gaps between them are ramps.
- **Three stone walls** in the valleys to the bridges, open at their arches and at the gate.
- **Bridges**: the two outer ones are ways past an exit. Market Bridge is floor as far as its round platform, and its two arms fade out.
- **Crawlers' Nest**: two covered ways with dashed sides.
- **Coast**: drawn from the game map, as the data has no sea.

## Left out on purpose
- The free-standing ruined walls, the low walls along the road, fences, the white shells and two huts.
- Lines for slopes that fall to the south: each would be only about 30 px long.
- floor-L1: the surveyor says nobody walks there.

## Checks
- Flood of the floor over all drawn walls and ledges: one piece, with ways at least 14 px wide. `reach` misses such cuts on this map.
- `lint` names 31 loose ends: ledge ends in the open, the sides of the wall openings and the two outer ends of the coast, which now lie on the edge of the canvas. All are meant.
- `drops` still lists thousands. I looked at the longer ones inside the drawn floor: they are ruined walls, low field walls, shells and the two huts. The tall ones I looked at lie in and behind the cliffs. I did not go through the whole list one by one.

## Unsure
- Market Bridge: the data's three arms, or the one straight line of the game map?
- Great Jeuno Bridge: about 150 px past the end of the data are added, to match its length on the game map.
- The ruined walls near the bridges are large, up to about 30 yalms long. An editor may want them drawn.
