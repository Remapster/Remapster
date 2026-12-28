import json,re
p='out/decor.svg'; s=open(p).read()
for a,b in [('M876,905 A20,20 0 0 0 916,905','M876,904 A20,20 0 0 0 916,904'),('M876,1015 A20,20 0 0 1 916,1015','M876,1016 A20,20 0 0 1 916,1016'),
 ('M1065,972 A20,20 0 0 1 1065,1012','M1064,972 A20,20 0 0 1 1064,1012'),('M1132,1143 A20,20 0 0 1 1172,1143','M1132,1144 A20,20 0 0 1 1172,1144'),
 ('cy="914"','cy="913"'),('cy="1006"','cy="1007"'),('cx="1074"','cx="1073"'),('cy="1134"','cy="1135"')]:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
w={k:re.search(r'id="water.stream-%s"[^>]* d="([^"]+)"'%k,s).group(1) for k in('west','east')}
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('streams-stay-ground','closed-houses','bank-arrow','north-west-terrace-no-way-up')]
h+=[{"id":"streams-need-floor-cut","for":["cartographer","reviewer"],"text":"For F006 the two streams are drawn as water.stream-west and water.stream-east, but floor-1 lies over them and hides them. Please cut them out of floor-1, with no wall or ledge along them: the thin edge is mine. The bridges floor-2 and floor-3 stay whole above the east one. West: "+w['west']+" East: "+w['east'],"applies_to":{"box":[771,931,1172,1108]}},
{"id":"closed-houses","for":["reviewer","cartographer"],"meant":True,"text":"The four stilt houses, which nobody enters, are half circles with a ring, as F008 asks. They cover the bulge of the court wall, the short front walls (wall-36, wall-37, wall-53, wall-54) and a few px of the terrace under the overhanging house. So decor-check reports their fill on those walls: that is meant.","applies_to":{"box":[876,904,1172,1144]}},
{"id":"rock-on-wall","for":["reviewer"],"meant":True,"text":"rock-hilltop has its own outline along wall-tf2465, so that no gap shows at its edge. decor-check reports that: it is meant.","applies_to":{"box":[1142,1046,1164,1069]}},
{"id":"bank-arrow","for":["reviewer"],"text":"The arrow at the bank is longer than the chamber and pales the walls beside it: see F001. That people cannot climb back is measured from the heights, not tried in the game.","applies_to":{"box":[1328,1088,1362,1190]}}]
json.dump(h,open(p,'w'),indent=1)
H=['house-north','house-south','house-west','house-east']; D=['house-dome-'+x for x in('north','south','west','east')]
R=[{"id":"F006","reply":"partly","text":"Both streams are drawn with the water class and a thin edge, along the data's water, but they do not show on the finished map yet: floor-1 lies over them, and compose puts water under the floor. The cartographer must cut them out first; the outlines are in handoff.json, streams-need-floor-cut. The west stream ends at the ledge wall-29; its last few px under the trunk bridge are left out. In 3D the beds look like dark, leafy mud, on a map whose game map shows none; I follow 65/1 for Z-01.","changed":["water.stream-west","water.stream-east"]},
{"id":"F008","reply":"fixed","text":"All four are now half circles 40 px wide with an rm-s-building outline and a ring for the dome, the round side to the court. I have no picture of 65/1 here, so I drew them from the finding's description: please compare the ring's size and place with house-dome.f8.","changed":H+D},
{"id":"F002","reply":"fixed","text":"The anchor is at 1347,1120, on wall-57, with the same turn. The head still lies in the narrow tunnel and the border still pales the walls, which is F001.","changed":["drop-bank"]},
{"id":"F003","reply":"fixed","text":"The half circles of F008 replace the old fills. They cover the whole inside of each house and its walls, so no floor shows in them. Their edge therefore does not run along the walls you named.","changed":H},
{"id":"F009","reply":"fixed","text":"The rock has the rock colour and two creases, with its outline along wall-tf2465. I have no picture of 65/1 here, so the creases are my own and may differ from rock-crease.i8.","changed":["rock-hilltop","rock-crease-hilltop"]}]
json.dump(R,open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Mamook, map 65/3, round r1

There is no feedback. Five findings, answered in replies.json.

- F006, partly: both streams are drawn, but the floor hides them until the cartographer cuts them out of floor-1.
- F008 and F003, fixed: the four stilt houses are half circles with an outline and a ring, and no floor shows in them.
- F002, fixed: the arrow's anchor lies on the bank.
- F009, fixed: the rock on the mound has the rock colour and two creases.

## Unchanged
- Steps on the dais in the west cave.
- No names: the game map prints only its title, and there are no exits to other zones.

## Unsure
- The houses and the rock follow the findings' words about 65/1, whose drawing is not in this folder.
- In 3D the stream beds look like mud, and the game map shows no water. They are drawn to match 65/1.
- The arrow is still too large for its place (F001), and the one-way drop is not tried in the game.
''')
