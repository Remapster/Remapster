import json
H=[
("sunk-rooms",None,"Rooms 431 to 436, with the three passages between them, lie 9 yalms under the plaza paving. Their thin outlines cross plaza floor and one wall corner on purpose; no plaza wall belongs there. The passages have an outline and no sub-area.",[884,1052,1164,1304]),
("gates-to-embassies",None,"The three short curved lines at the edge of the Quadrangle are the plaza's edge over the gates to rooms 431, 433 and 435. A player walks in under them; the dashed lines are the side walls below. They do not shut the way.",[944,1112,1108,1248]),
("underpass",None,"The way from the Quadrangle to the eastern stairs and the lifts runs under the plaza strip here (dashed). The solid lines across it at x 1101 and x 1142 are the strip's own edges.",[1098,1168,1146,1210]),
("palace-upper-floor",None,"The upper floor of the hall (5 yalms) is drawn over the ground floor (-2): audience room to the north, gallery round the opening, balcony to the south. The lines across the corridor at y 706 and y 942, and at x 973 and x 1075 beside the side chambers, are edges of the upper floor. The ground floor runs on below, north to the palace and out to rooms 438 and 439.",[944,700,1104,946]),
("balcony-width",["reviewer"],"The balcony is drawn as wide as the corridor (1009 to 1039). In the data it has a narrow neck (1018 to 1030) and a wider end (1005 to 1043); that left small boxes and doubled lines.",[1003,905,1045,944]),
("ring-walk",None,"The oval ring round the hall is an island nobody reaches, drawn as floor. Its outer and middle lines are smooth ellipses, up to about 3 px off the faceted model; the small blocks that stick out of it are left out.",[862,710,1186,954]),
("surroundings",None,"The two great circles, the arc, the platforms and the small towers are structures outside the walked floor. They are drawn as outlines without floor, as on the game's map, at their true places, so some sit a little off the game's map.",[470,470,1578,1578]),
("south-frame",None,"The frame round the south exit is open at the bottom so that the way to Upper Jeuno does not look shut. The game's map closes it.",[986,1340,1062,1430]),
("plaza-corner",["reviewer"],"The box at the south-west corner has no floor on purpose: its slab lies 9 yalms under the plaza.",[872,1243,908,1282]),
("beds-and-basin",["decorator"],"Not in the drawing, and needed for the place to make sense: the planted beds of the palace court (they leave a cross of paving), the planters round the plaza, the basin in the middle of the Quadrangle (1012-1037, 1152-1178), and the auction house front with its counter and round step (752-806, 992-1107).",[748,612,1204,1312]),
]
json.dump([{**({"for":f} if f else {"for":["decorator","reviewer"]}),"id":i,"text":t,"applies_to":{"box":b}} for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Notes, map 243/0, round 1

There were no notes from people and no open findings.

## Kept from earlier runs
- F003: the ring walk has unbroken outer, middle and inner lines on both sides, and its floor is filled out to the inner edge.
- F004: both west niches of the auction house are walled.
- F005: no line crosses the corridor between the Quadrangle and the palace at y 1008.
- F006: the sunk rooms are thin outlines only; no walls of theirs stand on the plaza.
- F007: the walls north of room 431 are a few joined runs, open at door _6r0.

## Moved or left out on purpose
- Corridor walls run straight at x 1009 and x 1039 from the plaza to the palace (traced at 1008 to 1011).
- The balcony south of the hall is as wide as the corridor.
- The narrow slit between the auction house landing and the west stairs (x 903 to 906) is one wall.
- Rooms are simplified by hand from the measured outlines.
- Two small tilted platforms (840-964, 1356-1442 and 1218-1274, 1167-1263) and the tower inside the void at (1085, 1075) are left out: the game's map does not show them there.
- Three wall ends are free on purpose: the ends of the stair walls at (858, 1065), (886, 1086) and (1163, 1101).

## Unsure of
- The upper floor of the palace covers much of the ground floor, so the openings to the side chambers of rooms 438 and 439 lie under a solid line.
- The floor of the lifts is drawn to y 1280, past the paving, so that it meets the exit.
- The planter rims are about 1 yalm high, at the climb limit. They are left to the decorator.
- Many drops the check still lists are planter rims, counters and roofs in the gallery picture. I read the tallest of the list, not every row.
- The heights span too little for the shading to show: the tone scale is at least 120 yalms, so the Quadrangle (-9) and the plaza (0) look alike.
""")
