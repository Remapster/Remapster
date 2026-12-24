import json
p='out/review-delta.json'; d=json.load(open(p)); d['coverage'].pop('D-14',None)
d['summary']="A clear map: all exits are open, and the cliffs, Zegham Hill's terraces and ramps, creeks, roads and names follow the data and the game map. One wall closes the north end of the timber bridge over the gorge; the rest are blemishes."
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
f("cartographer","F-8/a1",[714,956,732,966],["wall-24"],"medium","wrong","wall-24 closes the north end of the timber bridge",
 "wall-24 starts at (719,962) and runs along y 961 to (728,961), so a thick line lies across the north mouth of the bridge, between its sides wall-t1677f (716,962) and wall-t9e882 (724,962). The texture and height maps show the planks meeting the land there at one height, about -52 yalms, and the south end is drawn open. This is the crossing of the gorge at the height of the land, so it must read as open. Right: wall-24 starts at the top of the east side, (724,962), and goes on to (728,961) from there; nothing crosses x 717 to 723."),
f("cartographer","K-3/b2",[1372,370,1388,392],["wall-1","wall-4","wall-t741c4.1","wall-6","floor-24","floor-25","floor-26"],"low","correctness","Walls stop short of the ways past three exits",
 "At the Palborough exit wall-1 ends cut off at (1376,378) and wall-4 at (1382,387), while the sides of the way past (floor-24) start at about (1381,377) and (1383,382): gaps of about 5 px, so the mouth looks broken. The two exits to South Gustaberg join well and show what right looks like: each wall ends on the corner where the way past begins. The same at the two Oldton exits: wall-4 and wall-t741c4.1 at (1343,729) and (1352,734), wall-t741c4.1 and wall-6 at (1438,762) and about (1446,766). Also in: J-6, K-6."),
f("cartographer","J-7/a1",[1238,848,1250,860],["ledge-tbb4c1","ledge-t0f342","ledge-t9d25c","wall-24"],"low","design","Four lines end in a small fold or hook",
 "The end of ledge-tbb4c1 at (1240,851)-(1246,857) turns back on itself and draws as a blot with a hole, beside the ramp to the summit. The same at the end of ledge-t0f342 (1107,1016)-(1115,1019), and of ledge-t9d25c (904,1139)-(900,1145). wall-24 ends with a 4 px hook at (824,917)-(824,921) after it has met the cliff. The ramps themselves are right. Right: each line runs out in one stroke round the rock, without the last turn back, and wall-24 ends on wall-1. Also in: F-7, G-9, I-8."),
f("decorator","F-7/d4",[807,929,831,969],["drachenfall"],"low","correctness","The Drachenfall stencil spills over the south bank",
 "The stencil stands at y 929 to 969, but the creek falls between y 939 and 950 and the gorge water ends at about y 958. Its splash lies on the bank and over wall-2 at (808-830, 960-966), so the fall seems to land on dry ground. Right: the symbol stands a little higher and further west, about 8 px each way, so that its foot lies on the gorge water."),
f("decorator","C-8/d3",[412,1031,443,1050],["water.zeikt-gorge"],"low","correctness","The creek ends in a wedge at the west mouth of the gorge",
 "Past x 443 the water narrows to a point at (420,1042), while its walls wall-45 and wall-46 run on to x 412 with bare paper between them and the water. The game map fills the mouth with water from bank to bank. Right: the water keeps to the two walls up to their ends, (412,1040) and (412,1046)."),
f("compose","I-4/c3",[1136,520,1216,570],["floor-20"],"low","design","Steps of the height tone show as patches",
 "On the gentle slopes of the north valley and the east field the edges of the height tone show as faint blotches with jagged outlines, most clearly at zoom 3 and closer. The heights there change gradually, so the tone should read as smooth (H-03). Also in: J-4, J-5, I-5, L-7."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, North Gustaberg (106/0)

All 59 cells looked at. One medium finding: wall-24 lies across the north end of the timber bridge. Five low ones.

Unsure of:

- **Oldton Movalpolis.** Two exits share one label, as E-05 asks, but only the east one has an arrow. The picture of E-05 shows an arrow from each exit; a label here can carry one only. Not raised, as the decorator cannot draw it.
- **Zegham Hill** is set in the type door, two sizes below a region. It is clear of the lines in the picture, though `svgq labels` flags its box. Not raised, as the terraces leave no room.
- **West end of the gorge.** Rim, shore, dashed back of the bank and two tunnels lie close together. Each is right by the data, but a player may find it hard to read.
- **Drops.** `measure drops` lists some 1,600 beside walked floor without a line. I looked at the tallest and at those seen in the cells, not at each one; those were rocks, posts and slopes beside a drawn cliff.
- **Tone patches** (for compose) are faint and may not matter at normal size.
""")
