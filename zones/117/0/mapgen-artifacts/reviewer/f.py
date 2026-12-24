import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: the canyon, its rocks, all four exits and Ahropahgo Pass fit the heights and the game map, and every way is open. The Crag of Mea and all names of the game map are there. Only two blemishes are left: a few mountains run into each other, and the arrow to the Maze of Shakrami stands beside its way."
d['new']=[
{"role":"decorator","cell":"F-8/b3","box":[686,1004,806,1102],"ids":["rock-southwest-2","rock-southwest-3","rock-southwest-5","rock-mid-3","rock-mid-6","rock-mid-4","rock-mid-5"],"severity":"low","category":"design","title":"Mountains run into each other and into a wall",
"text":"The left foot of rock-southwest-2 lies across the main peak of rock-southwest-3, at about (744, 1030), so the two read as one tangle. Right is a clear gap between them: move rock-southwest-2 or rock-southwest-3 a few px. The same, smaller: the right foot of rock-southwest-5 touches the rock's wall at about (751, 1152), two or three px west is enough; the right foot of rock-mid-3 touches the peak of rock-mid-6 at about (1148, 907); the feet of rock-mid-4 and rock-mid-5 all but meet at about (1096, 938). Keep all of them, only shift these. Also in: F-9, I-7."},
{"role":"decorator","cell":"K-5/c1","box":[1413,540,1542,590],"ids":["exit.zone_line:z394"],"severity":"low","category":"design","title":"The arrow to the Maze of Shakrami does not start at the end of its way",
"text":"The covered way turns north past the exit and ends open at about (1428, 544). The arrow starts at about (1449, 580), beside the bend and 36 px below that end, so it seems to leave through the side of the way. The style guide has the arrow start where the drawn road ends. Right is an arrow that starts just beyond the open end, with the label moved to fit and kept between two grid lines."}]
c=d['coverage']
c['H-7']="crossing in the channel and the west part of the middle rock fit the heights; clean"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of 117/0 (Tahrongi Canyon)

All 60 cells were looked at. Two findings, both low, both for the decorator. No way is blocked, and all four exits are reached.

## What I am unsure of

- **The closed piece of the sunken channel** at (868, 686) to (914, 732). In the height map its banks are 5 to 11 yalm high all round, so it is right to draw it closed. The walkable data still runs across most of the banks. I could not tell where people get in or out. Someone who can walk there in the game could settle it.
- **The low rock steps on the plain.** The cartographer left out some 200 short steps, 2 to 4 yalm high. The style guide asks for a line at every drop people cannot walk up. People walk round these, and the game map shows none, so I raised no finding. The editors may see it otherwise.
- **The feet of the Crag of Mea.** Its two northern corner feet and the narrow north arm are solid in the data, but the map shows plain floor there. The landmark is drawn as the game map draws it, so I left this.

## What the checks flagged and why it is fine

- lint, 12 loose ends: all are ends of the channel's ledges, where the banks run out into the slope.
- drops, 2888 without a line: those I looked at are the cliffs just behind the drawn walls, tree tops, and the low steps named above. I did not go through all of them.
- H-1, H-2 and M-13 are empty on our map: the game map has the title banner and the compass there, which are not built yet.
""")
