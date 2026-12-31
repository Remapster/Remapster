import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Two groups of tunnels and chambers, true to the data and as the game map composes them, with all ways open. The burnt hole and the one shared name with its two leaders are drawn as the remarks ask, and nothing of the ticket is lost. One red arrow is missing, at the passage to 147/1 that people can only leave by; the ways that run into the hole also fade out just before it."
d['remarks']={
"decorator:burnt-hole":"followed: rim and hole are two flat fills with the outline and tears asked for, over the ends of both ways and clear of every chamber; the red arrow in L-8 is 5 px lower and its tail is clear of the hole",
"decorator:one-name-below-hole":"followed: one name in one line below the hole, a slanted leader that stops just before the way in L-8 and an upright one with its dot in the middle of the way from the east; the upper name and the brown arrow are gone. The name is 3 px east and 4 px down, to stay clear of the rim, which is fine"}
c=d['coverage']
c['K-8']="south chamber is whole and the passage to 147/1 is open, but its red one-way arrow is missing"
c['L-8']="hole, red arrow and slanted leader are as asked; svgq's leader flag is expected, as the leader stops before the way on purpose. The way fades out just before the hole"
c['M-8']="hole, dot and red arrow keep clear of each other; svgq's hook in the upright leader does not show, it is one straight line. The way fades out just before the hole"
d['new']=[
{"role":"decorator","cell":"K-8/d2","box":[1450,998,1484,1022],"ids":["floor-10"],"severity":"medium","category":"missing",
"title":"The passage people can only leave by has no red one-way arrow",
"text":"The brief marks the passage to 147/1 at (1471, 1008) as 'people only leave here', and nothing on the map says that there is no way back in. E-09 is not only about exits: where a one-way drop leads to another map, the map people leave from has the red arrow too, at the end of its way (Akaden, 2026-12-30; on the sheet: 'The way down to the next map has its arrow here too'). In mg view --of zone the tunnel goes on south-east from here and ends at a stone sill in L-8; W-05 names Beadeaux (147/1, L-8) as a tunnel that ends in a drop, under the red arrow. I could not measure the drop itself. Right: one stencil rm-one-way on decorations in the mouth of the passage, at about (1464, 1011), pointing out along the way, east and slightly north, its tail in the tunnel. Size 0.3 as for the other two, clear of both walls. It answers the handoff passage-one-way."},
{"role":"cartographer","cell":"M-8/b2","box":[1640,980,1672,1004],"ids":["floor-7","floor-9"],"severity":"low","category":"design",
"title":"The two ways fade out before they reach the burnt hole",
"text":"On the game map both ways run into the burnt hole at full strength. Here the way from the east (floor-7, end at x 1640) is nearly gone at the rim, from about x 1668 to 1647, and the west wall of the way in L-8 (floor-9, end at y 985) from about y 1004 to 990, so they seem to stop beside the hole instead of running under it. Right: the floor of each way goes on under the hole, so that compose's fade lies hidden there: floor-7 to about x 1606, floor-9 to about y 950. Both ends then still lie wholly under the hole, and none of the chambers behind is drawn. Also in: L-8/b2."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
