import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: one tunnel from the exit to Uleguerand Range up to a cave that ends at a crevasse nobody can enter. The walls follow the data, and the exit, its name and the pit are right. Two low findings on small steps in the ground are left."
d['new']=[
 {"role":"cartographer","cell":"H-4/a4","box":[970,550,998,590],"ids":["ledge-1"],"severity":"low","category":"correctness",
  "title":"The north end of ledge-1 runs up to 18 px east of the real step",
  "text":"North of y 584 ledge-1 goes straight up x 992 into wall-1. In the height map the step bends to the north-west there: at y 576 it lies at x 986 (-7.4 to -6.1 yalm within 4 px), at y 568 at x 978, at y 560 at x 974 (-7.4 to -6.1), and at y 552 it has become a slope. The strip between it and wall-1 is about 2 yalms higher than the cave floor, but the map shows it as part of that floor. Right: from (992,612) north to about (991,584), then along the step by (984,574) and (975,563) to an open end near (973,553). The part south of y 612 is right and stays. Also in: H-5."},
 {"role":"cartographer","cell":"I-11/c3","box":[1144,1394,1170,1430],"ids":["wall-3"],"severity":"low","category":"missing",
  "title":"The step in front of wall-3 at the bend has no ledge",
  "text":"A rock shelf runs along the foot of wall-3 on the inner side of the bend, about 14 to 16 px wide. Its edge is a sharp step of 1.2 to 1.5 yalms: at y 1400 from -13.6 (x 1144) to -12.4 (x 1148), at y 1416 from -14.9 (x 1148) to -13.4 (x 1156), at y 1420 from -14.9 (x 1156) to -13.6 (x 1160). The 3D view from (1120,1420) to the east shows it as a clear edge. By W-05 a shelf wider than 10 px has its ledge. Right: one ledge line from about (1146,1396) by (1149,1410) to (1165,1427), with both ends open, as the ground is a slope to the north and south of it; wall-3 stays. No red arrow, as people can walk round (E-09)."}]
json.dump(d,open(p,'w'),indent=1)
