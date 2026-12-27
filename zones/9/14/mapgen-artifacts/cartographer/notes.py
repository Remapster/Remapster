import json
h={e["id"]:e for e in json.load(open("out/handoff.json"))}
del h["floor-openings"]
h["way-9-13-hall-wall"]["meant"]=True
h["terrace-edges"]["text"]="The two bent lines in the hall are the parapets of the terraces, with a drop behind them. The south one ends at (928, 1037) and (1120, 1037) on purpose: there stairs go down north to map 9/15, between the parapet and the hall's side walls. The context floor north of both landings is those stairs, marked as not covered: only the hall's own high ceiling is over them. The north terrace has no way down into the hall."
h["hall-open-middle"]["text"]="The great hall keeps its full square of walls, as on the game map, but only the two terraces have floor. The middle is left without floor on purpose, and it has no hole or pit mark: it is the lower part of the same hall, the floor of map 9/15, and people walk down to it by the stairs. The game map fills the whole square. The hall's west and east walls are drawn by hand, on the thin wall slices in the picture."
h["rubble"]["text"]="A heap of fallen blocks lies across the southeast corridor. It has no wall lines on purpose, though svgq drops lists two drops there, and its small slabs of level 1 floor are left out: the game map draws the corridor through. It wants a landmark."
h["corridor-end"]["applies_to"]={"box":[1264,1139,1314,1165]}
h["corridor-end"]["text"]="The southeast corridor is open at its east end on purpose. The data stops at x 1280 with an open end and nothing beyond it in the zone. The context floor past it runs to x 1314 and has faded out by about x 1308; the game map's corridor fades out a little before that."
w=["decorator","reviewer"]
h["floor-holes"]={"id":"floor-holes","for":w,"text":"The eight small squares in the rooms are holes where people drop to the map below. Each is now marked as a hole and has its floor taken out (W-11), so compose fills it. The eight drop markers lie in the holes, not on floor, and that is right. By E-09 a hole has no red arrow: the arrows of the last map go. The game map leaves the holes out.","applies_to":{"box":[774,710,1274,826]}}
h["hall-stairs"]={"id":"hall-stairs","for":["decorator"],"text":"Stairs to draw on plain floor. On the south terrace two flights go down from its middle, one west (about x 946 to 972) and one east (about x 1076 to 1102), each from the parapet to the south wall (y 1053 to 1082), treads running north to south. North of each corner landing a flight goes on down to map 9/15 in the context floor (x 902 to 928 and 1120 to 1146, y 1037 northward), treads running west to east.","applies_to":{"box":[902,1003,1146,1082]}}
h["hall-wall-fade"]={"id":"hall-wall-fade","for":["reviewer"],"text":"In the preview the hall's west and east walls have a gap at about y 995 to 1012, just past the stairs' faded ends. The walls are unbroken in drawing.svg (wall-t61025, wall-t744f1): compose's fade mask reaches past the end of the way and also takes the wall that runs on there. It is for compose, not for the drawing.","applies_to":{"box":[894,990,1154,1040]}}
json.dump(list(h.values()),open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report, map 9/14, r0 (regeneration ticket)

The ticket asks for the style guide of today. There were no remarks and no open findings for the cartographer.

## Changed

- Holes (W-11): the eight small squares were already marked as holes, but the floor still ran on under them. It is now cut out along each line. compose fills them.
- Ways past the edge (E-02, E-03): the southeast corridor's end and the two stairs from the hall down to 9/15 were 16 and 22 px long; they are now 34 px each and fade out.
- The two stairs are marked as not covered. compose had dashed their sides, but only the hall's own high ceiling is over them (seen in 3D).

## Looked at and left

- Walls, doorways and laid floor already fit the guide: straight built lines, true door widths, pilasters left out. No line was moved.
- The great hall's middle has no floor and no hole mark. It is the lower part of the hall, on map 9/15, and stairs lead down to it. The game map fills the whole square.
- The warp platform keeps its line, open at the steps. `lint` lists its two short ends; they are meant.
- The rubble in the southeast corridor has no line. `drops` lists two drops there; the game map draws the corridor through.
- `reach` names the way to 9/13 at (902, 928): that is a door at -16, far above this floor.

## For others

- compose: its fade also cuts a gap in the hall's west and east walls, at about y 995 to 1012, although the walls are unbroken in the drawing.
- decorator: the red arrows at the eight holes go (E-09); the hall has four flights of stairs.
- Labels are the decorator's; nothing was done on them here.

## Unsure

- Whether the hall's open middle should stay bare. By the letter of W-11 it could be read as a hole, but the stairs make it a way down.
- Whether people can climb past the rubble: not tested.
- The corridor past x 1280 rests on the game map only.
""")
