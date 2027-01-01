import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena reads well: the way from the throne down the stairs, through the hall and door _4c2, through the gap in the colonnade and on to the road is open and at its true width, and the rim is closed as T-06 asks. Walls, sill, stairs, throne and braziers sit where the heights and the texture have them. Two blemishes are left: the foot of the rock looks like a part of the floor pattern, and the shadow under the dais is patchy."
d['new']=[
{"role":"decorator","cell":"G-7","box":[708,792,1169,1256],"ids":["rock-foot-n","rock-foot-s"],"severity":"low","category":"readability",
"title":"The foot of the rock reads as part of the floor emblem",
"text":"rock-foot-n and rock-foot-s mark where rock nobody walks on rises by 0.5 to 0.75 yalm (heights 167.0 to 167.6). They have the same class, rm-s-detail, as floor-emblem, which people walk over, so the hall shows one big cogwheel and nobody can tell the edge from the pattern. The place and the course of the two lines are right. Make them differ from the emblem: for instance give these two paths the paler class rm-s-slope and leave the emblem and its rings as they are. Also in: F-6, G-6, H-6, F-7, H-7, I-7, F-8, I-8, F-9, G-9, H-9, I-9, F-10, G-10, H-10."},
{"role":"compose","cell":"E-7","box":[621,915,650,973],"ids":["ledge-tc9895","ledge-t16bd1"],"severity":"low","category":"design",
"title":"The shadow under the dais edge breaks into patches",
"text":"The shadow at the foot of the dais (H-06) is wanted, but along x 621 to 650 it has a pale band at about y 928 to 936 and, on the south side, at about y 1112 to 1120, though the drop is about the same all along. It should run evenly from the hall wall to the stair border. Also in: E-9."}]
json.dump(d,open(p,'w'),indent=1)
