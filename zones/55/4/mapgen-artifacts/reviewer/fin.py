import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The map follows the data and the game map closely: ways, gates, bridges and shores are clean and join well. The gangplank from the south ship to map 55/3 is missing, so that passage is shut, and the west tunnel is drawn as open ground though it runs under rock."
d["coverage"]["H-10"]="south ship: both drawn gangplanks open, stern line has its gap; the third gangplank, at door _1j6, is closed by wall-69, see the finding"
d["new"]=[
{"role":"cartographer","cell":"H-10/d3","box":[1064,1274,1082,1298],"ids":["wall-69","floor-18"],"severity":"high","category":"missing",
"title":"wall-69 closes the gangplank from the south ship to map 55/3 at door _1j6",
"text":"The bow of the south ship has a second gangplank, at door _1j6 (1073,1286). It leads south to an island of map 55/3, but wall-69 runs across it and nothing is drawn beyond. This map's data stops there, so its own pictures do not show it. mg view with --of zone does: from (1062,1272) at yaw 140 the rail is open with planks behind it, and from (1073,1290) straight down the plank runs from about (1070,1277) to (1076,1294), about 5 px wide. The brief's passage to 55/3 at (1050,1284) is floating wreckage; this is the real way. The game map draws the hull closed, but a passage is open (E-01) and has a short way past it (E-02). Right would be: wall-69 open at the plank, about as wide as the drawn gangplank at (1086,1264), and a short floor in context going on south from there."},
{"role":"cartographer","cell":"G-8/b1","box":[854,942,880,978],"ids":["wall-2","wall-20","floor-1"],"severity":"medium","category":"design",
"title":"The west tunnel is drawn as open ground, not as a covered way",
"text":"The way between wall-20 and wall-2, about (866,944) to (866,976), is a tunnel with rock over it: mg view from (866,936) at yaw 180 shows the rock closing overhead, and from (866,960) at pitch 60 there is rock above. The game map shows solid land there. A tunnel the game map does not show openly is a covered way (E-08): the colour of the land, two thin dashed sides and open mouths. Drawn as now, it looks like an open beach beside the gate. Right would be: only this short piece as a covered way, with the east side of wall-20 and the part of wall-2 opposite it as its dashed sides, and the walls outside the tunnel as they are. Also in: G-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 55/4

Two findings, both for the cartographer: the missing gangplank to map 55/3 at door _1j6 (high) and the west tunnel, which should be a covered way (medium).

Unsure of:

- Whether the gangplank at door _1j6 is always there in play. The game map draws the hull closed at this spot. The zone's 3D data has the plank, and the brief lists the door like the one of the north ship, whose gangplank is drawn.
- Where exactly the tunnel's mouths lie. I judged about y 944 and y 976 from the 3D view.
- The unreached beach in I-6 ends in a straight edge at x 1216, where the data stops. I took it as meant (F-04).
- Whether players can drop from the high ground to the beaches at wall-27 to wall-30. The data does not say, so I raised no missing one-way arrow.

The tools' other lines: the three loose ends are two coasts that fade out and the end of the data. The gates _jj4 and _jj6 to _jj9 are open beside their boulders. The untraced drops I looked at closely are on the ships (galleries and deck edges the cartographer left out). I did not look at every drop in the list one by one.
""")
