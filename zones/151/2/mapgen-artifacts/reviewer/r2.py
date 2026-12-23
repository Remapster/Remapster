import json
d={"format":"remapster-review-delta/1","summary":"The north corridor now ends at its wall, as in 3D and on the game's map, and the stone door's stubs stand clear of the grid line. The plan follows the floor data and the game's map throughout, and every way is open. Two low points are left, both for compose: no height tone on the climbs, and a rough wall end past its corner.",
"notes":{},"coverage":{
"H-6":"corridor's south end closed at 782, corners joined, floor reaches the wall; clean but for the missing tone",
"I-6":"walls straight and on the floor's edge, as before","H-7":"bend and step to the wide hall unchanged, joined","I-7":"corridor mouth and cut corner unchanged, clean"},
"new":[{"agent":"compose","cell":"H-6/c1","box":[986,730,1126,915],"ids":["floor-1"],"severity":"low","category":"readability",
"title":"The climbs get no height tone: the whole floor is toned as one area",
"text":"Taken over from F003. map.svg has one tone for all of floor-1 (tone.L0.b0, white), though the floor runs from 7.8 to 56 yalm with a step of 15 yalm: 15.6 at (1120, 900), 32.7 at (1120, 760), 55.1 at (992, 760). The cartographer tried other tone heights and cut floor-1 into five pieces, and it stayed in one tone. The style sheet says an area that spans more than one band is banded inside; that does not happen here. Right: the north corridor gets lighter in bands as it climbs, and the west one, 31.8 at (830, 1120), at its high end. The halls stay plain. Also in: I-6, I-7, F-9."}],
"changes":[
{"id":"F001","status":"fixed","why":"both side walls run on to y 782 and wall-t1feae closes the end between them; the faded way is gone"},
{"id":"F003","status":"withdrawn","why":"a duplicate of the new finding for compose on the same fault: the cartographer showed that neither tone heights nor cuts in floor-1 change it, so the drawing cannot fix it; its points are carried there"},
{"id":"F004","status":"open","why":"compose has not changed the wobble; to be looked at again below"}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
