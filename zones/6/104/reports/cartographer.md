# Bearclaw Pinnacle (6/104), cartographer, r1

## This round
- F001, fixed: two steps in front of the wall now have a ledge line, at the arena's east side (ledge-1) and in the tunnel's bend (ledge-2). ledge-2 is a little longer at both ends than the finding asked, as the step goes on there. Nothing else moved.

There are no remarks, and there is no game map to compare with.

## Drawn
- The ice tunnel from the exit to Uleguerand Range up to the arena, all as natural walls. The 14 traced lines were a start; the gaps come from the height map and the walkable floor.
- The arena, closed in the north by the unseen wall that the data has there.
- Behind it, pale, the ice nobody reaches, and the black crevasse as a pit.

## Left out on purpose
- The tunnel west and south of the exit z066. The exit reaches across the whole tunnel, so nobody walks on there. The surveyor's note south-end reads this differently.
- The tops of rock shelves along the walls, the flat rock west of the crevasse, and the two rock lumps the surveyor named.
- Traced lines wall-td6145, wall-t50c7f and wall-t2b245 (past the exit), wall-tdbbcb and wall-t43fe0 (foot of the crevasse; its upper edge is drawn).

## Unsure of
- Whether the unseen wall closes the arena from side to side. The data leaves a gap of about 24 px at its east end; I closed it.
- Whether anybody can get down into the crevasse. The data has floor there but shows no sure way.
- Whether the tunnel past the exit is ever walked, for example in a cutscene.

## Checks
`svgq.py finish`: it names the three open ends of ledge-1 and ledge-2. They are meant: each step runs out there into a slope. The island it names is the ice behind the unseen wall. The drops it still lists lie past the exit or on rock outside the arena's rim.
