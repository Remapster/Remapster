# Windurst Walls, map 1: round 1

There were no notes and no findings.

- Islands: the floor runs to the water. The outer line is the island's foot, the inner lines are the banks the game's map draws, placed on the texture and height maps.
- Left out on purpose: the forest ground, the traced rims between bank and water, boulders and garden mounds, the frames in the water, everything past the residential exit.
- Added to what the game's map shows: the passage to Toraimarai Canal, the tower's entrance corridor, two islets in the south lake, the ground under the north-east bridge, the manor terraces.
- The game's map shows two islets north-east of the hero's house. The data has no ground there, so they are not drawn.
- Bridges are floor-L0, except the ends that pass over ground (north-east bridge and tower bridge), which are floor-L1 with the shore under them in walls-hidden.

## Unsure

- Whether players can get onto the forest ground. If they can, it needs floor.
- Whether the low bank lines are all real barriers. Some are only 1 to 2 yalms high; I kept those the game's map draws.
- The two round chambers beside the residential gate: drawn as closed ovals like the game's map.
- The grass mound in Yoran-Oran's garden (about 1.4 yalms) has no line.
- Door _6n5 is inside Shantotto's house and touches no outline.

# Round 2

All five findings are fixed; `replies.json` has the details.

- F002: rooms 401, 402 and 404 reach their back corners. The terrace lines behind them follow.
- F006: the bank by Yoran-Oran's manor runs up to the house.
- F011: the mound by the south-east bridge is an island of its own, with the way south of it open.
- F009: the bank ends on the bay of Shantotto's house.
- F012: the two south islets have the thin shore line.
