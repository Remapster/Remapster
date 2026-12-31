# Report, review r1 of map 200/3

No open findings. F001, the free-standing rock column at (947, 991) in G-8, is fixed: it is drawn as wall-11. All 10 cells were looked at in r0, and in r1 the six at and round the change. Both new remarks, north-way-covered and arrow-to-map-2, are followed.

## Routes

- West passage (E-8) to the north gate (F-7), by F-8: clear. The red arrow says the west end is one way; the dashed sides say the way north runs on under something.
- West passage (E-8) to the big chamber (H-7), by F-8, G-8, H-8: clear. The rock column at (947, 991), raised in r0 (F001), is drawn, and the way reads as open on both sides of it. Walked again in r1.
- Junction in H-8 to the two dead ends, (928, 952) in G-7/G-8 and (988, 1076) in H-8: both closed all round, as on the game map.
- Big chamber (H-7) to the furnace room (I-7), by H-8, I-8: clear, stairs read as stairs, the door is open.
- Junction in I-8 to the four side rooms: each has its archway.
- Junction in I-8 to the east passage (J-8): clear, open and fading. The west arm of that corridor ends at a wall, as on the game map.

## Unsure

- **East end, (1280, 1056).** The brief gives a passage to 200/14 and the walkable data runs on, so the map is open there. The zone's geometry shows a brick wall right across, and the game map closes the corridor. Kept open (E-01). The cartographer's handoff east-passage asks the editor whether people get through; if not, the end should be closed.
- **Rock column, (947, 991).** Drawn at the size of its foot in the height map, about 14 by 7 px. Higher up, in the texture, it is about 12 by 2 px. W-08 on the dungeon page, of 2026-12-30, asks for its outline; the review of 2026-12-27 was older than that.
- **Red arrow, (682, 992).** At size 0.4 its head has only about 0.3 px free on each side by the decorator's handoff, less than the 2 px of E-09. The remark sets the size and also wants floor free on both sides; the size was followed. It reads well. An editor who wants more room can ask for 0.3.
- **Furnace, (1184, 858).** Not on the game map. It is large and people walk round it, so it stays.

## Checks

- lint names one loose end, wall-1 at (991, 991): the rock spur between two ways, also on the game map.
- drops names three spots without a line, all in the furnace room, at a pillar and the furnace: no ledges. Two more are at door _5kr.
- stops.geojson is empty. reach, doors, labels, leaders and decor-check are OK. The map has no labels: the game map prints none, and no way leads to another zone.
