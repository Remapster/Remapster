import json
p='out/review-delta.json'; d=json.load(open(p))
c=d['coverage']
c['J-10']="ways, field and the cave mouth in b4 open and level; clean"
c['K-10']="the crystal cave is closed at its dashed sides, open to both ways; door _7f4 stands free inside it, so it needs no line"
c['J-11']="the pit's east end meets both walls, the cave mouth in d1 is open and level; clean"
c['K-11']="the way to Woh Gates is open and goes on dashed; clean"
d['summary']="The map is complete and reads well, and all that the last review settled still stands. The new rule W-05 is not on it yet: at the eleven cave mouths that people can only drop out of, the red arrow is there but no ledge line runs across under it. The arrow to Leafallia still starts beside its road."
d['remarks']={}
d['new']=[{"role":"cartographer","cell":"H-11/c1","box":[804,908,1178,1356],
"ids":["wall-28","wall-23","wall-t0174e","wall-te94ea","wall-40","wall-43","wall-25","wall-14","wall-34","wall-20","wall-t21cae","wall-13","wall-5","wall-t26ff1","wall-t73d5c","wall-22","wall-46","wall-t0ad89","wall-32","wall-t621b1","wall-tcb81b","wall-12"],
"severity":"medium","category":"missing",
"title":"No ledge line across the eleven cave mouths that end in a drop",
"text":"W-05: where a covered way ends in a drop, the ledge line runs across it, under the red arrow. All eleven arrows of the decorator's remark cave-drops-one-way are there, but each mouth is open, with no line across. In the height map the ground falls about 7 to 8 yalms at each, from about 2 px inside the mouth to 6 px outside it (at H-11 from -33.0 at y 1341 to -40.8 at y 1349), and stops.geojson has drops at the same eleven. Right: at each mouth one short natural wall (rm-s-wall) on the edge of the drop, with both ends on the side walls. About here, from side wall to side wall: "
"F-8 (813, 994) wall-28 to (820, 993) wall-23; "
"G-9 (871, 1095) wall-t0174e to (871, 1104) wall-te94ea; "
"H-7 (1035, 917) wall-40 to (1043, 918) wall-43; "
"H-8 (1037, 994) wall-25 to (1045, 994) wall-14; "
"I-8 (1164, 963) wall-34 to (1173, 963) wall-20; "
"H-9 (1082, 1193) wall-t21cae to (1081, 1201) wall-13; "
"I-10 (1163, 1218) wall-5 to (1171, 1218) wall-t26ff1; "
"G-10 (857, 1224) wall-t73d5c to (857, 1233) wall-22; "
"G-10 (871, 1319) wall-46 to (870, 1327) wall-t0ad89; "
"H-10 (987, 1321) wall-32 to (987, 1327) wall-t621b1; "
"H-11 (1037, 1346) wall-tcb81b to (1044, 1346) wall-12. "
"The side walls, the dashes and the floors stay as they are. The other cave mouths are level in the height map and stay open. Also in: F-8, G-9, H-7, H-8, I-8, H-9, I-10, G-10, H-10."}]
d['changes']=[{"id":"F003","status":"open","why":"unchanged: the arrow still starts at (742, 1462), about 10 px south of the way, while the way fades out at x 733, y 1445 to 1452"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
i=s.index('## Routes'); 
head="""# Review r0, map 267/0 Kamihr Drifts (regeneration ticket for W-05)

The map does not have the new rule yet, so it goes back to the cartographer with one medium finding. All 35 cells were looked at; the rest is in good order. F003 (the arrow to Leafallia, low) is still open.

## The new rule W-05

- At eleven cave mouths people can only drop out: F-8, G-9, H-7, H-8, I-8, H-9, I-10, G-10 (two), H-10 and H-11. Each has its red arrow and none has the ledge line across. Raised as one finding, with a place for each line.
- I measured the heights through every cave mouth on the map. Only these eleven fall about 7 to 8 yalms; the others are level or a slope. `stops.geojson` has its drops at the same eleven.
- The line over the ice in J-7 and K-7 already runs under its arrow.

"""
s=head+s[i:]
s=s.replace("The arrow to Leafallia starts beside its road: raised.","The arrow to Leafallia starts beside its road: F003, still open.")
s=s.replace("## Not sure\n\n","""- The eleven one-way cave mouths, on the ways above: the arrow says down, but the mouth looks like an open way: raised.

## Not sure

- **Where the arrows' tails end up**: they start at the mouth, so only 1 or 2 px of a tail will show behind the new line. The decorator may have to move an arrow back by a px or two once the lines are drawn; the remark allows that.
- **`svgq.py reach` after the change**: the lines close one end of each cave. Every cave keeps an open end, but a one-way link may then show up as a split. I did not try it.
""",1)
open('out/report.md','w').write(s)
