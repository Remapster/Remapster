# Report of the reviewer, map 91/0, r0

All 94 cells were looked at. F009, F010 and F011 are fixed. There are two new findings for the cartographer: five false gaps in the ledges (medium, sends the map back) and field walls drawn too short (low).

The ticket: the sea is drawn under Bastore Sea and on to the edge of the map, in the west, north, east and south. The name stands on full colour. `water-names.json` is not in my folder, so I could not compare the places with it. I go by the decorator's notes in `labels.json`: Bastore Sea and Fountain of Promises are at its places, and Fountain of Partings is 14 px further south, off a grid line.

What I am unsure of:

- **The five ledge gaps.** They were there in my last review and I passed over them. The walkable floor in the data runs over all these ledges, also where they are drawn, so it does not say where people can climb. I go by the steps in the height map, the texture map and the 3D view. The fence on top may or may not stop people in the game.
- **Two tall towers north of the fort wall, near (1282, 664) and (1303, 676).** In the 3D view they hang in the air above open grass. The floor below them is walkable and the game map does not draw them, so I ask for nothing. An editor who knows the place could say whether they stand on the ground in the game.
- **Leaders of the two fountains.** N-08 wants none for ponds. The names stand over 200 px away and the game map draws the leaders, so I raised nothing.
- **Trees.** The game map draws 36 narrow trees, the map 21 broad ones. I accept the decorator's reason.
- **Brutus's Field.** The tool counts 104 px to its anchor, a little over the 100 px of N-10. The name is about 13 px from the field's edge, so I accept it.

What the tools print and I do not raise:

- doors: nine doors have no line across them; their openings are open and a little wider than the door.
- lint: I did not check all 188 loose ends one by one. Those I saw in the cells are field walls, ledges, platforms, the fort's stairs and the coast at the map's edge.
- labels: Batallia Downs [S] and Sauromugue Champaign [S] lie on the sea, as on the game map.
- leaders: the two fountains' leaders end on their ponds, which are water and not floor.
- decor-check: the keep's fill lies up to its own outline, and the road touches a tower of gate _2j5 as it passes through.
- drops: in the field trim I followed up the longer drops beside walked floor, not every short one. The tall ones in the rampart trim outside the fort wall are strays, by the surveyor's handoff.
