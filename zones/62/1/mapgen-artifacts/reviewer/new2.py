import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The lava is now drawn as brown pits up to their lines, the gold is gone, and the bridges and side walks between them stay floor and open. The names, the arrow of z1qa and the cauldron are put right, and every exit can be reached. What is left is for compose: the floor's height tone, which is uneven in a few places."
d['new']=[
{"role":"compose","cell":"I-13/c3","box":[1086,1590,1190,1706],"ids":["floor-1","floor-8"],"severity":"medium","category":"wrong",
 "title":"Climbing exit roads have lost their height tone",
 "text":"The road to Wajaom Woodlands climbs from 1 yalm at (1088, 1590) to 30 yalm at (1180, 1696) (halls), but its floor has the tone of the main floor, #eac883, all the way. In the last review it still went lighter in steps, as H-02 asks of a long ramp. The same height has different tones elsewhere: the tunnel at (1055, 677) lies at 20 yalm and is #f0d7a6, two shades lighter, and the road at (1830, 672) at 10 yalm is #edd095, while the road at (1090, 890), also at 10 yalm, is #eac883. Right is one scale for the whole map (H-01), with the shades going lighter up each of these roads. Also in: F-9, G-9 (15 to 20 yalm), I-7."},
{"role":"compose","cell":"J-6/d4","box":[1308,816,1328,858],"ids":["floor-6"],"severity":"low","category":"wrong",
 "title":"The south end of the west walk is darker, though it is level",
 "text":"From y 817 down to its end at y 857 the upper walk on the west side of the chasm has the tone #eac883; north of that it is #edd095, with a hard edge across the way where the tunnel comes in. The walk is level there, about 6 yalm (halls), and the walk on the other side, just as high, keeps the lighter tone to its end. Right is the lighter tone down to the end of the walk. Also in: J-7."}]
d['changes']=[
{"id":"F001","status":"open","why":"The patch between x 1362 and x 1376 is still there, now #e2c07d between #edd095 on both sides, on floor that climbs from 7.7 to 9.9 yalm."},
{"id":"F002","status":"fixed","why":"The upper bridge at y 736 and both walks beside it have one tone, with no edge across the way."},
{"id":"F003","status":"fixed","why":"wall-43 is gone. The upper tunnel's edge stands alone and the crossing reads clearly; wall-42 is as it was."},
{"id":"F004","status":"fixed","why":"The arrow points straight up from the end of the road and keeps clear of the hall beside it and of the name."},
{"id":"F005","status":"fixed","why":"The name stands right above the road and the arrow, between two grid lines, inside the frame and clear of every line. One line is fine there."},
{"id":"F006","status":"fixed","why":"All pools, the six chasm parts and the four parts in the great halls are closed pits, brown up to their lines. Bridges and side walks are floor and open, and the rocks stand where the texture has them."},
{"id":"F007","status":"fixed","why":"The six gold shapes are gone, and the brown pits show in their place."},
{"id":"F008","status":"fixed","why":"The cauldron stands at (478, 1103) as two circles with the paper colour inside, in the place and size of the texture. Whether its radii are those on 62/2 cannot be seen from here."}]
json.dump(d,open(p,'w'),indent=1)
