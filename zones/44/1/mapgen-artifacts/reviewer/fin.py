import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The island reads well: all glades and beaches are joined, every covered way is open, and coast, mountains and palms follow the game map. What is left are small blemishes on the shore, the islets and the mountain strokes. No name is missing, as the game map prints none but the title."
def f(role,cell,box,ids,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity='low',category=cat,title=title,text=text)
d['new']=[
f('cartographer','J-8/d4',[1316,1082,1340,1106],['wall-109'],'correctness','An islet is drawn as part of the east coast',
 "wall-109 runs round the round islet near 1327,1092 as if it were a spur of the coast. In the texture it lies free in the water, about 17 px wide, with a narrow strip of water between it and the shore south of it; the game map also draws it as a ring at the coast. Right would be a closed outline of its own at about 1318 to 1336, 1084 to 1100, and wall-109 following the shore south of it, from about 1348,1096 to 1322,1104. Where the strip is too narrow for two lines, move the shore line a few px south. The decorator's water.bay then has to follow the new shore. Also in: J-9."),
f('cartographer','I-7/b4',[1096,834,1160,940],['wall-112','wall-113','wall-114','wall-115','wall-116','wall-117','wall-118','wall-119'],'design','The islets have lines at full strength',
 "S-02 gives islets nobody can reach lines of half opacity. These eight closed outlines in the water have no data-unreached mark and are as dark as the walls beside the floor. Put data-unreached=\"1\" on each of the eight. The coast itself stays as it is. Also in: G-7, H-6, F-8."),
f('cartographer','H-7/a4',[950,936,978,950],['wall-66','wall-63','wall-40','wall-42','wall-56','wall-58'],'design','The beaches end in square corners',
 "At both ends of the north, west and east beach the shore line turns at a right angle and meets the rock with a short straight piece, so each beach looks like a box set against the coast. Beside sand the line is natural (W-01). Let the shore line bend in and run to the rock at a slant over the last 10 to 15 px, with the floor's edge along it. Also in: G-7, I-7, F-8, F-10, I-8, I-9."),
f('cartographer','I-11/d1',[1180,1342,1196,1368],['wall-111'],'correctness','The east end of the south-east bay is pinched to a spike',
 "Near 1184 to 1190, 1346 to 1366 the two sides of the inlet stand about 3 px apart and run together in a dark blot at 1190,1346. In the texture the water there is about 5 to 9 px wide, from x 1184 to between 1188 and 1192, up to y 1344, where the data ends. Move the west side to about x 1181 and close the end with a small round bend, as at the end of the south-west bay. The decorator's water.southeast-bay follows it."),
f('decorator','H-8/d4',[1048,1064,1084,1112],['mountain.main','mountain.east'],'readability','The strokes of two mountains cross',
 "The right foot of mountain.main and the left foot of mountain.east lie over each other near 1050 to 1082, 1070 to 1110: their outer lines make an X and the shading doubles. On the game map the peaks stand one behind the other and no line runs through another. Move mountain.east about 20 px east, or make it a little smaller, so that the feet only meet; keep it clear of wall-70 and wall-71. Also in: H-9."),
f('decorator','F-10/d2',[808,1262,822,1272],['palm.10'],'readability','A palm frond touches the shore line',
 "The left frond of palm.10 ends on wall-106 near 811,1268, so the two dark lines run together. Move the palm about 5 px east; it then still stands clear of palm.11 and the glade."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 44/1

All 30 cells were looked at. Six findings, all low: four for the cartographer, two for the decorator.

## Unsure

- South channel: the floor runs across a strip of very shallow water, as on the game map. The floor data has a gap there, and nobody has checked in the game that people can wade across.
- Islets: S-02 speaks of islets that only the game map has. These are in the data as well. I read the half opacity as meant for them too, as nobody can reach them.
- Covered ways: they come from the floor data. The game map shows no link between the glades.

## Checks

- Lint names six loose ends. Four are the open coast in the north and west, where the water fades out; two are the open steps of the pier.
- Drops lists many places without a line. The ones I looked at are the sloping foot of the rock beside a drawn wall, bushes and small rocks. I did not look at each one.
- Reach names one island without a way in. The map has no exit, so that is right.
""")
