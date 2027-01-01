# Review r0, map 9/3 (regeneration ticket #1741: red arrow at the round drop)

The arrow the ticket asks for is not on the map yet: no role has run since the ticket was opened. F003 stays open for the decorator, now as medium. F002, the shade in the four closed necks, is fixed. Nothing new was found.

## Findings

- F003, decorator, open, medium: the round drop in the hall has no red arrow (W-11). It was low because of a doubt whether the shaft is a pit; the ticket settles it as a round drop. The ticket's example (1056,991) is tight, with a wall corner about 12 px behind it. About (1046,985), in front of the passage from the north rooms, has more room.
- F002, compose, fixed: the floor in all four necks has the same colour as the rooms.

## Routes

- Beaucedine Glacier to the round hall: F-10, F-9, F-8, G-8, H-8. Stairs, bend and the two north rooms of the west block read as one way. Nothing raised.
- Round hall down to map 9/4: H-8. Ledges and the dark open part are clear, but nothing says that people can drop here: F003.
- Round hall, west side: H-8, G-8. The southwest ledge leads to the southeast room of the west block and by the door at (890,1056) to the west elevator. The neck north of that elevator ends at a wall, as the feedback asks.
- Round hall to the north elevator: H-8, H-7. In by (1056,953), then the room with the hole, the northwest room and the door at (1030,864). The neck at (1056,896) ends at a wall.
- Round hall to the east elevator: H-8, I-8. In by (1094,1056), then the room with the hole, the northeast room and the door at (1184,1030). The neck at (1152,1056) ends at a wall.
- Southwest ledge to the south elevator: H-8, H-9. In by (992,1091), then the room with the hole, the southeast room and the door at (1018,1184). The neck at (992,1152) ends at a wall.
- Between the two ledges of the hall: they do not meet on this map. The shaft reaches the wall at the west and the south, as in the texture and in 3D.
- Game map beside the whole map: it draws the hall as a plain circle and each block as one open square with a small cross. The ledges, the holes and the narrow doors come from the data.

## Checks

- lint, reach, labels, leaders, decor-check and drops: nothing found.
- doors: a wall through _i9u, _i9v and _i9w. These lie flat in the floor, over the three square holes (handoff pits), so no opening is needed.

## Unsure of

- The unseen plate at -0.8 yalm over the shaft: if it holds people up in the game, the shaft is a pit (W-12, brown, no arrow). I go by the ticket. Only a try in the game can tell.
- Whether the game closes the three square holes at times, by the doors _i9u, _i9v and _i9w.
- Maps 9/4, 9/13 and 9/15 may still say "Lift" where this one says "Elevator" (F001); this folder does not show them.
