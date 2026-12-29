import json
D=["decorator","reviewer"]
h=[
{"id":"no-exits","for":["reviewer","decorator"],"meant":True,"text":"The map has no exit and no passage in the data, so no wall is open to the outside. All halls hang together through their doorways: the whole floor is one island on purpose.","applies_to":{"box":[800,832,1248,1280]}},
{"id":"joined-doorways","for":["reviewer"],"text":"Between a corridor and the next hall the data has a passage about 5 px long. Two walls that close would run together, so each corridor is drawn up to the hall's wall, with one wall line and one opening 8 px wide. Between two corridors (y 1024, y 1152, x 864, x 1184) the one line stands in the middle of the passage. The doors _24t and _24u are such openings: the wall line stands at x 995 and 1053, 3 px from the door, so svgq doors says 'no line'; both are open."},
{"id":"narrow-doorways","for":["reviewer"],"text":"The game map draws most ways between corridor and hall as wide as the corridor. They have their true width here, 8 px (dungeon.html R-06)."},
{"id":"left-out","for":D,"text":"Left out on purpose: the free-standing pillars (about 4.8 px, under 9 square yalms), the pillars along the walls, and the shallow niches of closed gates in the outer hall walls. The drops svgq finish lists are pillar bases. The game map draws none of these."},
]
for i,b in {"west":[954,919,966,938],"east":[1082,919,1094,938]}.items():
    h.append({"id":f"stairs-north-{i}","for":["decorator"],"text":"Stairs with real treads, 0 to 4 yalms, climbing south; the brief calls it a ramp. The floor is left plain. A sloping strip runs along each side. The box is about the flight.","applies_to":{"box":b}})
h.append({"id":"stairs-centre","for":["decorator"],"text":"Stairs of the same kind, 0 to 4 yalms, climbing north. The box is about the flight.","applies_to":{"box":[1018,1110,1030,1129]}})
h.append({"id":"stairs-south-west","for":["decorator"],"text":"Stairs of the same kind, 0 to 4 yalms, climbing west. The box is about the flight.","applies_to":{"box":[886,1242,905,1254]}})
h.append({"id":"stairs-south-east","for":["decorator"],"text":"Stairs of the same kind, 0 to 4 yalms, climbing east. The box is about the flight.","applies_to":{"box":[1143,1242,1162,1254]}})
for i,b,t in [("west",[822,918,842,938],"0.5 yalm"),("east",[1206,918,1226,938],"0.5 yalm"),("centre",[1014,1046,1034,1066],"about 1 yalm, with a sloping way up at its south side")]:
    h.append({"id":f"platform-{i}","for":D,"text":f"A low platform with a blue round surface in the middle of the hall, {t} over the floor. It is walkable floor without a ledge, and the game map draws nothing there.","applies_to":{"box":b}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Silver Sea Remnants, map 76/4: cartographer, r0

There were no remarks and no findings.

**Drawn.** All halls and corridors of the one storey, as laid floor with straight built walls, in three groups: West Halls, Centre Halls and East Halls. These group names are mine; the game names no areas. The east half is the mirror of the west half about x 1024, as in the data.

**Moved on purpose**
- Corridors run up to the wall of the hall they join (about 5 px longer than in the data), so that one wall line stands there and not two that run together.
- Every doorway has its true width, 8 px. The game map draws most as wide as the corridor.

**Left out on purpose**
- Pillars, small wall bumps, and the niches of closed gates.
- A ledge round the three platforms: they are 0.5 yalm and about 1 yalm high, and people walk onto them.

**What the checks say**
- `lint` finds nothing.
- `reach` lists the whole floor as an island, as the map has no exit. It is marked as meant.
- `doors` says "no line" at _24t and _24u, as the wall stands 3 px beside each door. Both are open.
- `drops` lists only drops of 1.3 to 1.5 yalms. Those I looked at are pillar bases.

**Unsure**
- The pairs of walls between the two halls at the upper left, and at the upper right, are 6 px apart, true to the data. They read as a narrow dark band. One shared line would be calmer.
- The centre platform (1024, 1056) is right at the limit of a ledge. I left it without one, as a sloping way leads up and the game map draws nothing.
- The brief calls the five climbing corridors ramps. The 3D view of the north west one shows treads, and the others look the same from above, so I named them to the decorator as stairs.
''')
