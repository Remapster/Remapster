# Report: 205/4 Ifrit's Cauldron, decorator, r1

No remarks. One finding, F001: fixed. The two patches are gold now, as on the game map; they were paper in r0.

- Landmarks: the two brown patches of the game map, in the southwest corner and at the corner before the jungle tunnel. Both are hollows about 3.5 yalms deep in the height map. They are gold inside, with one line on the open side.
- The dark hollows in the chambers are not drawn: the game map shows none of them.
- Water, stairs, rooms: none on this map. The brief lists no water or rooms, and the game map draws neither these nor stairs.
- Label: Yhoator Jungle, the only name on the game map besides the title. It stands on one line under its arrow, which now starts just past the end of the drawn way. The game map prints it on two lines.

## Unsure

- What the two patches are in the game. The walkable data runs over them, but the height map shows them as deep hollows, and the game map sets them apart from the floor.
- Gold marks buildings on other maps. Here it only follows the game map's colour (L-01).
