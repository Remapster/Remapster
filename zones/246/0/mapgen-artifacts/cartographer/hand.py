import json
R=["reviewer"];B=["decorator","reviewer"]
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
h("airships-out",B,"Note airship-decks: the cabins and decks of the four airships are left out. Each gangway platform is open towards the pit on its whole face (doors _6us, _6ut, _6uu, _6uv and _ou4): that is where the ship docks, not a missing wall.",[896,520,1300,1528]),
h("dock-ledges",B,"The narrow strip round each pit is the bare ledge at the foot of the dock wall, drawn as floor out to y 524 and y 1523. The broad paved quay on one side is the way players use. The line between quay and ledge starts where the quay has risen over 1 yalm above the ledge, so its outer end is free on purpose. The ledge on the far side of each pit is an island nobody reaches.",[908,524,1288,1524]),
h("dock-rectangles",B,"The game's map draws a large rectangle round each dock (about x 898 to 1093 and 1103 to 1297). It is the top of the brick wall, which the brief lists as not floor, so it is not in the drawing.",[896,520,1300,1528]),
h("bridge-storeys",B,"The passage, the Duty-Free Shop (469) and the Chocobo Stables (468) lie 8 yalms under Harbor Bridge: dashed walls and thin outlines. The two long U shapes in the street are the railings of the stairs down to the passage, open at the end where one steps in. The gaps in the dashed walls at x 1050 to 1069 (north) and x 1126 to 1146 (south) are the feet of these stairs.",[990,986,1276,1062]),
h("shared-edges",R,"Each shared wall is one line: between the two terminal rooms of a pair, between rooms and hall, and where the passage meets the two shops (there the room outline alone, x 1033 and x 1163).",[944,838,1252,1210]),
h("lower-jeuno-road",R,"The road past exit z6u2 follows the floor the brief lists, to y 1284. The pictures show it only to y 1160; the rest repeats the arc of the way to Qufim Island turned over, whose edges it matches where both show. F013 asked for a road down to y 1440: what the texture shows there is now marked as the great ring wall (surveyor's ring-walls), so the road does not follow it.",[650,1097,746,1290]),
h("ring-arcs",["decorator"],"The game's map draws the great ring walls of Jeuno west of the bridge as arcs. They are no floor and are not in the drawing.",[320,680,896,1504]),
h("tower-landmarks",["decorator"],"The middle of the tower (735, 1024) has a low ornament the game's map marks with a small square. The outlined block in the eight-sided court (782 to 793) is a wall with no floor in it.",[711,986,813,1062]),
h("street-blocks",R,"The closed boxes at both ends of the street (x 829 to 867, and beside the gate at x 1357) are railed-off strips nobody walks. The brown beams south of the bridge (y 1062 to 1072) are not walked either; the game's map draws them as a second line.",[829,984,1392,1072]),
h("gatehouse-doors",R,"The four _ou5 doors stand in the pillars of the two beams across the gatehouse, seen in the 3D view: no way through the side walls, so they stay shut there.",[633,706,710,773]),
],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write('''# Port Jeuno, map 246/0: cartographer, round 1

The whole map is drawn new from the traced lines and the pictures.

## Notes
- airship-decks: followed. No cabins or decks; the pits are open, and each gangway platform is open towards its pit.
- terminal-rooms: followed. All eight rooms (470 to 473, 495 to 498) are filled floor on level 0 with solid walls, open 8 px at each of their 16 doors.

## Earlier findings
- F001, F002, F003, F006, F008, F009, F010, F012, F017, F018 and F019 are kept.
- F013: not repeated. It took the ring wall for the road. The road now ends where the brief ends it (y 1284).

## Moved or left out on purpose
- The four docks share one shape, and so do the four halls. Traced lines were moved 1 to 4 px for that.
- The gap of 4 px between the corner stairs and the bridge is one wall now, at y 986 and y 1062.
- The niches of the dock walls, the pillars of the tower and the gatehouse, and the counters are left out.
- The rectangles round the docks and the ring walls of the game's map are not floor and are left out.
- At the bridge to the Residential Area the full width is drawn. The game's map shows the narrower strip between the kerbs.

## Unsure
- The Lower Jeuno road south of y 1160: no picture shows it. Its shape is the Qufim way turned over.
- The Qufim passage past y 697: the last 11 px follow the game's map only.
- Whether players can step on the ledge round the pits.
''')
