import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has today's style guide: straight built walls and light laid floor in the corridors, an uneven ring of natural ground, two holes filled to their lines, faded ways at the four passages, faint stairs on every climb, and rightly no labels. Every way is open and all walls join. Three low blemishes are left, all for compose: no height tone on the climbs, a stray stair line on each landing, and two free wall ends cut square."
d['coverage']['F-9']="stairs drawn over the west climb, a stray line on the landing at (769, 1120), no height tone"
d['new']=[
{"role":"compose","cell":"I-7/b1","box":[1112,828,1128,841],"ids":["stairs-north-1.half0","stairs-north-2.half1","stairs-north-4.half2","stairs-north-5.half3","stairs-west-2.half4"],"severity":"low","category":"wrong","title":"compose adds a stair line in the middle of each level landing",
"text":"map.svg has five stair lines that decor.svg does not have, one halfway between each two flights: at (1120, 834), (1120, 772), (1084, 736), (1028, 736) and (769, 1120). The height map is level there: 23.7 yalm from (1120, 840) to (1120, 827), 31.8 at (1120, 772), 39.9 at (1084, 736), 47.6 at (1028, 736), 23.7 at (769, 1120). So the flights run into each other and the landings read as stairs. Right: these five lines are gone and each landing is plain floor, as the decorator drew it. Also in: H-6, I-6, F-9."},
{"role":"compose","cell":"I-8/b1","box":[1115,984,1124,1000],"ids":["ledge-t4d7e6"],"severity":"low","category":"design","title":"The two free ends of the idol platform's line are cut off square",
"text":"ledge-t4d7e6 ends in the open at (1118, 988) and (1118, 996), on both sides of the ramp. In map.svg it is still one plain stroke with square ends at full width. W-10 wants a line that ends in the open to taper to a point. The line is only about 30 px long, so two tapers of 28 px do not fit; that may be why it got none. Right: both ends taper over a shorter length, and the line keeps its full width round the back of the platform."}]
d['changes']=[
{"id":"F004","status":"fixed","why":"at (904, 1043) the rough wall-tda7f2 now ends in a round corner on the straight wall-t15c1d; no point juts out"},
{"id":"F005","status":"open","why":"still so in this drawing: tone.L0.b0 is the only tone, though the north corridor climbs from 15.6 to 55.7 yalm, the west one to 31.8, and the east one goes down to 7.9. H-02 wants a long ramp to go from shade to shade. Also in: I-6, I-7, F-9, J-8"}]
json.dump(d,open(p,'w'),indent=1)
