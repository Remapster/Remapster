import json,re
isl=[f"wall-{i}" for i in range(112,120)]
rocks="wall-88 wall-t291ac wall-t3097f wall-t4c568 wall-89 wall-tb7cc7 wall-97 wall-t511f2 wall-tbec1a wall-t17fe1 wall-t89bcf wall-tc88df wall-99 wall-90 wall-te3d3a wall-t90fc1".split()
r=[("F001","The islet has its own closed outline, wall-120, at 1318 to 1336, 1084 to 1099, with data-unreached like the others. wall-109 now follows the shore south of it. The shore is up to about 3 px south of the texture there, so that water shows between the two lines. The decorator's water.bay has to follow.",["wall-109","wall-120"]),
("F002","All eight have data-unreached=\"1\", and so has the new islet wall-120. The coast is unchanged in this respect.",isl+["wall-120"]),
("F003","At both ends of the north, west and east beach the shore line now runs to the rock at a slant over about 14 to 22 px, and the floor's edge goes along it. The six short end pieces are gone. This trims small corners of walkable sand, at most about 7 px.",["wall-64","wall-65","wall-41","wall-57","floor-15","floor-5","floor-12","wall-66","wall-63","wall-40","wall-42","wall-56","wall-58"]),
("F004","The west side stands at about x 1181 and the end is a small round bend at 1185 to 1190, 1344. The two lines are 7 to 9 px apart there. The decorator's water.southeast-bay has to follow.",["wall-111"]),
("F007","Done together with F002: the eight outlines, and the new islet wall-120, have data-unreached=\"1\".",isl+["wall-120"]),
("F008","All sixteen outlines are out and the floor is closed under them. The brief lists these boulder tops under Not floor: no outline, and the floor runs on under them. I had missed that. I could not settle whether they stop a player: in the height map their sides rise about 1.5 to 4 yalm, more than the climb of 1 yalm, and the surveyor writes that people walk round them, but the walkable floor has no hole there. If the editors want them shown, both maps need them.",rocks+["floor-1","floor-4","floor-5","floor-7","floor-8","floor-12","floor-13","floor-14","floor-15","floor-17"])]
json.dump([{"id":a,"reply":"fixed","text":b,"changed":c} for a,b,c in r],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='boulders': e['text']="The boulders on the sand have no outline and the floor runs on under them, as on 44/2 and on the game map (F008). Their sides rise about 1.5 to 4 yalm, so people probably walk round them; this was not checked in the game."
    if e['id']=='shore': e['text']=e['text'].replace("1190,1346","1187,1344")
h.append({"id":"shore-moved","for":["decorator"],"applies_to":{"box":[806,934,1355,1387]},"text":"Shore lines moved in r1, so the water has to follow: south of the islet near 1327,1092, which is now free in the water (F001); the east end of the south-east bay near 1187,1344 (F004); and the slanting ends of the north, west and east beach, near 954,948, 1094,948, 820,1082, 820,1222, 1196,1050 and 1196,1190 (F003)."})
json.dump(h,open('out/handoff.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace("# Report, map 44/1, round r0\n\nThere was no feedback and there are no findings.\n","""# Report, map 44/1, round r1

There is no feedback. Six findings, all fixed.

## Changed in r1
- F001: the islet at the east coast has its own outline, and the coast runs south of it.
- F002, F007: the islets have lines at half strength.
- F003: the shore of the three open beaches runs to the rock at a slant.
- F004: the east end of the south-east bay is wider and round.
- F008: the 16 boulder outlines are out and the floor is closed. The brief asked for this already; I had missed it in r0.
""")
t=t.replace("- 16 boulders, and the pier on level 1.","- The pier on level 1.").replace("and small boulders and rocks.","the boulders, and small rocks at the beaches.")
t=t.replace("still lists 966 drops","lists 1035 drops").replace("I looked at the tallest 40 or so in the list, not at each one.","In r0, with 966, I looked at the tallest 40 or so in the list, not at each one. The boulders now add to them.")
t=t.replace("## Unsure\n","## Unsure\n- Boulders: whether they stop a player was not checked in the game. Their sides are steep, but the walkable floor has no hole there.\n")
open('out/report.md','w').write(t)
