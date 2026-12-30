import json
p='out/review-delta.json'; d=json.load(open(p)); c=d["coverage"]
c["I-8"]="corridor from the northeast hall to the middle room, both doorways open; svgq doors says no line at _216 only because its gap is 9.6 px between end points, 7 px clear"
c["I-9"]="hall closed but for the corridor in the west, platform clear; no exit or name belongs here"
c["H-7"]+="; svgq doors says no line at _217 for the same wide gap, it is open as meant"
c["G-8"]+="; svgq doors says no line at _218 only because the wall ends lie outside its strip, it is open as meant"
c["H-9"]+="; svgq doors says no line at it for the same reason, it is open as meant"
d["summary"]="The curved lower ends of both north halls now read as out of reach: pale outer walls, the ledge at full strength with its shadow, and no red arrows. The doorways have about their true width. Halls, corridors and middle room match the data and the game map; only four tiny dark ends on the pale walls are left, for compose."
d["remarks"]={"cartographer:lower-ends-unreached":"followed","decorator:no-arrows-north-halls":"followed"}
d["new"]=[{"role":"compose","cell":"G-6/a4","box":[841,832,845,836],"ids":["wall-18","wall-20"],"severity":"low","category":"design",
"title":"The pale walls end in a dark stub at the ledge",
"text":"The last 1.7 px of wall-18 above the ledge, at (843, 833), are drawn at full strength while the rest of the line is pale (F-03). It shows as a small dark dot at zoom 1. In drawing.svg the wall is one piece with data-unreached, so the stub is made where compose joins it to the ledge. Right would be the pale line running down to the ledge's upper side. The same at (949, 833) and at both ends of wall-20, (1099, 833) and (1205, 833). Also in: I-6."}]
d["changes"]=[{"id":"F001","status":"fixed","why":"All twelve doorways have 10 px between the end points and about 7 px clear in the finished map, against 6.4 px true width. They stay centred and read as open."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 for regeneration ticket #327, map 73/2

The reason of the ticket is met. The curved lower ends of the two north halls keep their floor, as the remark `lower-ends-unreached` asks, but their outer walls are pale and the ledge in front of them has full strength and a shadow. The two red arrows are gone, as `no-arrows-north-halls` asks. F001 (doorways) is fixed.

New: one low finding for compose, a dark stub of 1.7 px at each end of the two pale walls.

## Routes

The map has no exits; people arrive in the four halls and leave from the middle room, so each walk starts in a hall.

- Northwest hall to the middle room, G-7, H-7, H-8: open through three doorways and up the stairs. Nothing raised.
- Northeast hall to the middle room, I-7, I-8, H-8: open through three doorways and up the stairs. Nothing raised.
- Southeast hall to the middle room, I-9, H-9, H-8: open through three doorways and up the stairs. Nothing raised.
- Southwest hall to the middle room, G-9, G-8, H-8: open through three doorways and up the stairs. Nothing raised.
- Northwest hall north to the curved end, G-7 to G-6: the ledge closes it, and the pale wall says nobody gets there. `stops.geojson` has an unseen wall along the same line.
- Northeast hall north to the curved end, I-7 to I-6: the same.

## Unsure of

- The ledge at I-7 was not tried in the game. The remark takes it as the same piece as G-7, and the data has the same unseen wall there.
- The curved end has the same floor tone as the hall, though it lies 4.5 yalms lower. One step of tone is 15 yalms here, and the remark says the floor stays, so I raised nothing. The ledge, its shadow and the pale wall carry the difference.
- Map 73/7 has the same hall with a red arrow, by the earlier zone finding. I see only this map, so somebody should check whether that arrow should go too.
""")
