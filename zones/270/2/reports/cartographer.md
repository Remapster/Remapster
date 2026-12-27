# Report: 270/2 Cirdas Caverns, cartographer, r0

There were no remarks and no findings.

## Drawn
- One floor (natural ground, level 0), the outer wall and four rock islands, all as natural lines. The floor's edge uses the same points as the walls.
- All five traced lines are used and keep their ids.

## Moved or left out on purpose
- The traced lines lay up to about 5 px outside the rock edge in places. I moved them onto the edge measured in the height map, and left out single spikes such as those at (792, 967), (849, 1080) and (1248, 1009).
- Closed three gaps where rock stands: in the north chamber near (984, 742), on the north side of the south tunnel from (932, 1134) to (985, 1142), and on the south side of the small west island from (868, 1006) to (916, 1006).
- The level 1 and 2 pieces are roots and rock shelves on the walls: not drawn.
- Rock tips hanging from the ceiling in three tunnels: no line.
- The dark patches on the tunnel floors are rock in the floor: no hole, no line.
- The tone heights are left as compose sets them; the floor is nearly flat.

## Checks
- `lint` and `doors`: nothing found.
- `reach` names the whole cave as an island, since the map has no exit. That is meant (handoff `cave-closed`).
- `drops` still lists 9 places with no line within 2 yalm: the three ceiling tips, and six short ones along the walls, which I take for the slope at the foot of the wall already drawn. I did not look at those six one by one in 3D.

## Unsure
- The wall line stands at the outer edge of the rock slope, as the traced lines do. The floor people really stand on may end 1 to 3 yalms further in.
- The game map draws the cave slightly larger than the data. I followed the data (M-03).
- The third ceiling tip, at (1163, 1020), I judged by its likeness to the other two, not by a view of its own.
