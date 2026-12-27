import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"H-9":"unchanged, door _jk6 open, junction and store chamber; clean","G-10":"unchanged, spiral chamber and store chamber; clean","H-10":"west loft without a stair is paler now; clean"})
d['coverage']["G-7"]+="; the tip of the north-east one is in the tunnel mouth, see the finding"
d['summary']="All five open findings are put right: the rock has its outline, the two lofts step back, the basins are greener, the four banks have their arrows and the way to 56/2 is dashed. Two blemishes of the new arrows are left, both low."
d['changes']=[
{"id":"F001","status":"fixed","why":"The rock at 853,1137 has one closed natural outline, no floor inside and no hole or pit fill."},
{"id":"F002","status":"fixed","why":"wall-76 and wall-85 are drawn at half strength in the finished map, and both floors are as they were."},
{"id":"F003","status":"fixed","why":"water-1 to water-4 show the greener pond colour, and water-5 keeps that of the river."},
{"id":"F004","status":"fixed","why":"Each of the four banks has one red arrow across its ledge, tail on the bank at about 15 yalms, head on the lower floor, clear of the pools."},
{"id":"F005","status":"fixed","why":"The sides of the way to 56/2 are dashed and fade out, like those of the way to 56/5."}]
d['new']=[
{"role":"decorator","cell":"G-7/d1","box":[914,834,940,862],"ids":["drop-north-east"],"severity":"low","category":"readability",
"title":"The tip of the north-east arrow is in the tunnel mouth",
"text":"The head of drop-north-east ends at about 927,839, between the two walls of the tunnel that goes north from the hall (its mouth is at about v 850). So it reads a little as the way into the tunnel and not as the drop to the hall's floor, and E-09 wants room around the head. Right: the same arrow about 8 to 10 px farther south, still across wall-42, with its tail on the bank clear of wall-43 and its tip in the hall."},
{"role":"compose","cell":"G-7/d3","box":[924,892,942,906],"ids":["wall-42","wall-44","wall-47","wall-49"],"severity":"low","category":"design",
"title":"The arrows' light border fades the ledge lines",
"text":"Beside each red arrow the ledge it crosses is washed out to a pale brown for about 8 px on both sides, here wall-42, so the drop looks partly open just where the arrow marks it. The hall's east wall at about 942,865 is paler beside the arrow too. E-09 asks for a soft light border, but L-06 lets a halo take no line. Right: the border lightens the floor only, and the lines keep their full colour up to the arrow. Also in: G-8 (wall-49), H-8 (wall-44, wall-47)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review after the zone review, 56/6, Periqia

All five open findings are fixed. Two new ones, both low, are about the red arrows.

Unsure of:

- **Size of the arrows:** each is about 96 px long, some 60 yalms on this map, and the four are now the strongest thing in the halls. The stencil has one size, so this is no finding; the editors may want a smaller one for maps of this scale.
- **One arrow for each bank:** each bank has a ledge on two sides and an arrow on one only. F004 asks for one at each bank, so I left it.
- **The light border over lines:** E-09 asks for the border and L-06 keeps lines out of a halo. I read them together; the editors may see it otherwise.
- **Whether people can drop there:** I took this from the zone review. This folder shows the heights, but not that the game lets people jump.
- **The rock in the round cave and the paler lofts** are drawn as the style guide has them; the game map shows neither.

The checks: lint names three short door jambs, which are right. Reach names two places at the east edge, both explained. Labels: none on this map.
""")
