import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='aft-way-slant']
d={e['id']:e for e in h}
def put(i,box,text):
    d[i]['text']=text; d[i]['applies_to']={'box':box}
put('aft-west-stairs',[836,1519,1076,1632],"Remark west-flight: the only stairs to the Main Deck, in three flights. 1) From the deck, steps climb south, x 847 to 922, about y 1535 to 1563, to a landing at height 2.93 (x 847 to 938, y 1563 to 1626). 2) From there a flight climbs east, between about x 938 and 981, to the landing at 4.0 (x 981 to 1076, y 1563 to 1626). 3) From that landing the wide stairs climb north, x 974 to 1076, from y 1560 to the fade at y 1520 (floor-3, on context). The foot is open to the north only. Both landings are flat and get no stair lines. A stair.* shape or an arrow left from the last run that leads east out of the landing at 4.0 is out of date. The cartographer leaves plain floor.")
put('aft-east-closed',[1070,1556,1214,1632],"Remark west-flight: there is no way up in the east. wall-tc369d runs on down x 1076 to the south wall and closes the landing at 4.0; wall-t1963d is the shop's back wall. The bare paper between them, the hull and wall-t87139 is meant, as this deck's data has no floor there. No stairs, name or arrow belong there.")
put('original-stern',[833,1447,1220,1706],"The stern differs from the original 220/101 on purpose (remark west-flight, F002, F003). The brief's table lists nothing, because mapgen leaves out what lies nearer than 2 yalms. What the last run said here, that the original most likely needs the same change, no longer holds: the remark says the way down is not that of 220.")
h.append({"id":"aft-stair-core","for":["decorator","reviewer"],"applies_to":{"box":[974,1447,1076,1520]},"text":"The bare paper north of the fade of floor-3, between the walls at x 974 and 1076, is meant: the wide stairs go on up there to the cabin of the Main Deck, which is not on this map."})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Report, 58/101, round r0

Only the stern changed: floor-1, floor-3 and wall-tc369d.

- **west-flight**: done, and checked in 3D. The landing at height 4.0 is floor now. The wall at x 1076 runs on down to the south wall at y 1630, so nothing is open to the east. The way past the landing is the wide stairs going north: floor-3 lies at x 974 to 1076, y 1560 to 1520, and fades out there. The foot in the west stays open to the north.
- **shut-door**: still met. A wall closes the corridor at x 855, with nothing drawn past it.
- The change on master (`title.json`) is not in this folder and was not touched.
- There were no open findings, so there is no `replies.json`.

## On purpose

- The rail at x 847 has no line of its own, as it stands about 10 px from the hull.
- The rail between the west flight and the cabin floor is the line at y 1556, not y 1563, as it was.
- `svgq finish` still asks to look at door `_1m6`. It starts at 9.4 yalms, far above this deck, so nothing is drawn for it.

## Unsure

- The decorator's shapes are not in this folder. Stair lines from the last run may still lead east out of the landing; the handoff says so.
- The last report guessed that 220/101 needs the same change at the stern. The remark says the two ships differ there, so I took that back. I have not seen 220.
''')
