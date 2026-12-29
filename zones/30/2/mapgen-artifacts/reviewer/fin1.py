import json
p='out/review-delta.json'; d=json.load(open(p))
d['changes']=[
 {"id":"F001","status":"fixed","why":"wall-7 now runs on as one line round the plateau, and wall-41 stands at the foot of the cliff; both follow the heights, and the pocket beside wall-21 stays without floor."},
 {"id":"F002","status":"fixed","why":"the top goes on north and tapers out at (1516, 889) beside wall-14, as on the game map, and wall-42 is the foot. x 1516 instead of 1512 is right, as it keeps to one height along the line."},
 {"id":"F003","status":"fixed","why":"wall-43 is a closed pale wall like wall-11, and knoll-g9 is gone from the decor, so it shows once."},
 {"id":"F004","status":"fixed","why":"wall-16 starts and ends on wall-15, and the two share one line between; the dark streak is gone."}]
d['new']=[{"role":"compose","cell":"L-8/a1","box":[1493,938,1527,978],"ids":["wall-14","wall-23","wall-42"],"severity":"low","category":"readability",
 "title":"Dark dots where pale lines meet",
 "text":"Lines with data-unreached are see-through, so where one ends on another the overlap shows as a dark dot as wide as the line: at (1497, 974), (1521, 951) and (1523, 943) here. The drawing is right, as each line ends on the other. Right would be one even tone at the join, for example with all pale lines laid down solid as one group and the opacity set on the group. Also in: L-7, I-9 (wall-41 on wall-21), K-10 (wall-16 on wall-15)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
