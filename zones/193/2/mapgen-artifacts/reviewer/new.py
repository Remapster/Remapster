import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is clean and close to the game map: every way is open, the walls follow the rock, and the exit and both passages are right. One rock pillar in the south hall has no outline though two like it have one. The rest are small blemishes in what compose adds."
d["new"]=[
{"role":"cartographer","cell":"H-10/c4","box":[1038,1322,1051,1332],"ids":["wall-1","wall-2"],"severity":"medium","category":"missing","title":"The third rock pillar of the south hall has no outline",
"text":"At (1045, 1327) a rock column stands in the hall and the map shows plain floor. In the height map it rises from about 28 to 44.5 yalm, and in 3D (mg view 193/2 --at 1025,1345 --yaw 45 --height 30) it is a thick column people walk round, unlike the low stalagmites near it. Over 30 yalm it is about 9 by 7 px, some 20 square yalms by my estimate, so over the 9 of W-08 and as large as the two pillars drawn as wall-1 and wall-2. walkable.geojson counts it as floor, which is probably why it was missed. Right: one closed natural outline (rm-s-wall) round it, about x 1040 to 1049 and y 1323 to 1331, with its inside taken out of the floor as at the other two. No hole or pit mark. The low stalagmites stay without a line."},
{"role":"compose","cell":"H-5/b3","box":[982,636,1002,646],"ids":["floor-2","floor-3"],"severity":"low","category":"design","title":"A seam crosses the floor at both passages",
"text":"At y 641 the floor of the way to 193/1 changes tone in a straight edge from wall to wall. At x 1280 to 1281, y 985 to 998, a darker strip crosses the way to 193/15. E-02 asks for floor that goes on without a seam. Right: the tone runs on over the edge of the map's floor and only then fades. Also in: J-8."},
{"role":"compose","cell":"I-7/d1","box":[1178,830,1191,836],"ids":["stairs-d.half0","stairs-h.half1"],"severity":"low","category":"wrong","title":"Two stair lines on slopes without steps",
"text":"map.svg has two lines that decor.svg does not: stairs-d.half0 at y 832 to 834 and stairs-h.half1 at y 962, each alone between two flights. The texture shows no steps there and the decorator left these straight parts plain on purpose (handoff rock-steps); a slope without steps is plain floor (F-08). Right: no line there. Also in: J-7, J-8."},
{"role":"compose","cell":"H-5/b4","box":[1012,662,1032,682],"ids":[],"severity":"low","category":"design","title":"Edges of the height tone do not reach the walls",
"text":"Between the first two bends the darker shade ends in a cut corner near (1029, 678) and leaves a lighter strip along the north wall near (1022, 666). In the east way the same shows at (1209 to 1223, 859 to 870). It reads as a patch on the floor. Right: a change of shade crosses the way from wall to wall in one clean line. Also in: I-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 193/2, Ordelle's Caves

All 18 cells were looked at. One medium finding for the cartographer, three low ones for compose.

What I am unsure of:

- **The third pillar (H-10/c4).** The game map draws none of the three pillars. The two drawn ones pass W-08 by size, and this one is as large, so I ask for it as well. Its area, about 20 square yalms, is my estimate from two height lines, not a traced outline.
- **Its floor in the data.** walkable.geojson counts the pillar as walked floor, which also gives the floor's height range its top of 44.4 yalm.
- **Stair lines on the nine bends.** The texture has rough rock steps there and the game map draws none. I took the decorator's reason as good (F-08). An editor may prefer plain floor in a natural cave.
- **The two single stair lines from compose.** They may be meant, to fill the space between two flights. I found nothing in the style guide that asks for them.
- **Drops.** The check lists 50 without a line, the tallest 1.9 yalm. Those I compared with the pictures are the feet of the cave walls, stalagmites and the pillar above, so I raised no ledge. I did not open each one up close.
- **The exit arrow** points south, not west as in exits.json. It matches the game map, so I left it.
""")
