import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map reads at once and follows the game map; all three passages are open and both new remarks are followed. One thing is missing: the free-standing rock column in the cave way at G-8, which people walk round."
d['remarks']={"cartographer:north-way-covered":"followed","decorator:arrow-to-map-2":"followed"}
d['coverage'].update({
"E-8":"the way west fades out open; the red arrow points left at (682, 992) in size 0.4, as arrow-to-map-2 asks. Its head nearly touches both wall lines, where they already fade; the remark sets that size, so no finding",
"G-8":"the free-standing rock column at (947, 991) is missing; stairs faint and inside the corridor, laid floor meets the cave without a gap",
"I-7":"door _5kr is open, corridor and stairs are right; the drops named in the furnace room are its pillars and the furnace, no ledges",
"I-8":"the four side rooms are open at their archways, shared walls are one line, the junction north is open",
"J-8":"the bend and the wide part match the texture; the west end is closed as on the game map, the east end is open to 200/14 as the brief says (a brick wall stands there in the zone's geometry: open question to the editor)"})
d['new']=[{"role":"cartographer","cell":"G-8/d2","box":[940,987,954,994],"ids":["floor-4"],"severity":"medium","category":"missing",
"title":"The free-standing rock column in the cave way is not drawn",
"text":"At (947, 991) a rock column stands in the middle of the way, from the floor to the ceiling, and people walk round it on both sides. The map shows empty floor. The handoffs cave-pillar and left-out call it about 3 by 2 px, but it is larger: the height map has no floor from x 940 to 954 and y 987 to 994, about 14 by 7 px at its widest and about 20 square yalms; the texture, cut higher up, still shows a gap of about 12 by 2 px. The dungeon page (W-08, 2026-12-30) asks for a closed outline with bare paper inside round such a rock from about 10 px across, also where the game map leaves it out. Right would be: one small closed natural outline (rm-s-wall) with few points inside that box, longer from west to east, and its inside taken out of floor-4. About 8 px of way stay free on each side of it; keep both open. Leave the walls of the way and the spur wall-1 as they are."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 200/3

One finding, for the cartographer: the free-standing rock column at (947, 991), G-8, is not drawn. All 10 cells were looked at. Both new remarks, north-way-covered and arrow-to-map-2, are followed.

## Routes

- West passage (E-8) to the north gate (F-7), by F-8: clear. The red arrow says the west end is one way; the dashed sides say the way north runs on under something.
- West passage (E-8) to the big chamber (H-7), by F-8, G-8, H-8: clear, but the rock column at (947, 991) is missing: raised.
- Junction in H-8 to the two dead ends, (928, 952) in G-7/G-8 and (988, 1076) in H-8: both closed all round, as on the game map.
- Big chamber (H-7) to the furnace room (I-7), by H-8, I-8: clear, stairs read as stairs, the door is open.
- Junction in I-8 to the four side rooms: each has its archway.
- Junction in I-8 to the east passage (J-8): clear, open and fading. The west arm of that corridor ends at a wall, as on the game map.

## Unsure

- **East end, (1280, 1056).** The brief gives a passage to 200/14 and the walkable data runs on, so the map is open there. The zone's geometry shows a brick wall right across, and the game map closes the corridor. Kept open (E-01). The cartographer's handoff east-passage asks the editor whether people get through; if not, the end should be closed.
- **Rock column, (947, 991).** The last review let it go as under 9 square yalms, by the texture. The height map gives about 20 square yalms at the foot, the texture about 6 higher up. How wide it is where people are stopped lies between the two. W-08 on the dungeon page, of 2026-12-30, is newer than that review.
- **Red arrow, (682, 992).** At size 0.4 its head has only about 0.3 px free on each side by the decorator's handoff, less than the 2 px of E-09. The remark sets the size and also wants floor free on both sides; the size was followed. It reads well. An editor who wants more room can ask for 0.3.
- **Furnace, (1184, 858).** Not on the game map. It is large and people walk round it, so it stays.

## Checks

- lint names one loose end, wall-1 at (991, 991): the rock spur between two ways, also on the game map.
- drops names three spots without a line, all in the furnace room, at a pillar and the furnace: no ledges. Two more are at door _5kr.
- stops.geojson is empty. reach, doors, labels, leaders and decor-check are OK. The map has no labels: the game map prints none, and no way leads to another zone.
""")
