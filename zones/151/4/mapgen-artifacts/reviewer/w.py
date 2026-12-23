import json
d={"format":"remapster-review-delta/1","summary":"","notes":{},"coverage":{
"G-5":"arena wall and long west ramp follow the texture; the buttresses under the ramp are not drawn",
"H-5":"corridor and dashed passage are right; the terrace edge is open over door _479, so the bridge seems to lead onto the terrace; the arena wall over the passage at y 656 is meant; the corridor's north end stops without thin sides",
"G-6":"west bridge, both ramps, spur and nests agree with heights and 3D; the open ledge ends at 933,708 and 925,722 are the foot and the head of the ramps, fine",
"H-6":"middle platform, bridges, spurs, steps and channels agree with the 3D view; the ends of ledge-1 are where the side steps run down, fine"},
"new":[
{"agent":"cartographer","cell":"H-5/a4","box":[980,690,1004,702],"ids":["ledge-tec48e","ledge-tab373"],"severity":"med","category":"correctness",
"title":"The terrace edge is open above door _479, so the north bridge seems to lead onto the terrace",
"text":"ledge-tec48e and ledge-tab373 stop at x 986 and x 998 at y 697, and the floor runs on between them. It reads as a level way from the middle platform onto the north terrace and its ramps. The terrace is at 72 yalm, the bridge below it at about 59.7: in the 3D view a wall about 12 yalm high stands there, with door _479 at its foot. The way goes under the terrace. Right: carry the terrace edge on across x 986 to 998 at about y 697 as one curve, solid, as the arena wall already crosses the same passage at y 656. Keep the passage below open and dashed (wall-ta9850, wall-4), and the bridge's sides as they are. The line is the edge of the upper floor, not a shut door; a door report on _479 is then expected."},
{"agent":"cartographer","cell":"G-5/d4","box":[936,676,1048,706],"ids":["ledge-tb7ff7","ledge-t8f785"],"severity":"low","category":"missing",
"title":"The buttresses under the two long ramps are not drawn",
"text":"Under each long ramp solid rock buttresses stand out about 6 yalm into the arena, with alcoves between them (3D view from 975,725 to the north-west; both texture layers). They rise steeply from the ground at 56 yalm to the ramp, and the map shows plain floor there. Right: a simple outline of each, joined to ledge-tb7ff7 on the west side and to ledge-t8f785 on the east, a few points each, with the floor between them open. Traced pieces to start from: wall-t4c67d, wall-tf628e, wall-ta96d5. Also in: H-5."},
{"agent":"compose","cell":"H-5/a1","box":[980,574,1004,592],"ids":["floor-2"],"severity":"low","category":"design",
"title":"The north corridor's open end has no thin fading sides",
"text":"At the east end of the entrance corridor (H-9) the walls run on as thin lines that fade. At the north end, over floor-2 (y 576 to 588), there are none: both walls stop square at y 588 and the floor beyond is one pale patch. Right: the same thin fading sides as at the east end."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
