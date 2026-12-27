import json
d={"format":"remapster-review-delta/1",
"summary":"The map reads well and follows its original as it is now. One way is drawn too far: at D-7 new rocks stand across it at about x 558, but the map runs on behind them to x 447. The tunnel at F-6, the cave at K-6, the gone cave at F-10 and the closed way at I-9 stand as drawn.",
"remarks":{},
"coverage":{
"S1":"tunnel closed by a dashed line at its far end, mouth open. The walkable data stops at the mouth, but in 3D, from outside and from inside, nothing bars it and the new rocks leave a gap to it; stays",
"S2":"blind sea cave, open to the beach, dashed line at its north end. The 3D view shows the hollow and its open mouth, no new barrier; stays, though the walkable data is broken at the mouth",
"S3":"way drawn to x 447, but the new rocks close it at about x 558 and the walkable floor ends there: raised",
"S4":"west sea cave gone with its floor, dashes and exit; the texture shows closed ground there and the shore line runs through",
"S5":"way closed at y 1216 where the walkable floor ends; the low fence at the gate has walkable floor through it, so no line",
"whole":"beside its original only the exits, their labels and arrows and the ends of their ways differ; roads, water, hills, buildings and the five names are the same. The game map and the texture show no other change. No exit labels, as there are no exits"},
"new":[{"role":"cartographer","cell":"D-7/d1","box":[446,815,572,874],"ids":["wall-tccfd0","wall-td1b43","floor-1"],
"severity":"medium","category":"wrong","title":"The way at D-7 runs on behind the rocks that close it",
"text":"The way is drawn as open floor to x 447, some 110 px past the point where a player stops. Place 4 of the table has three new rocks (iwa_p1_m, iwa_p2_m, iwa_p3_m) at (556,848) to (560,856). In the 3D view from (564,853) to the west they stand side by side across the narrow way, from rock wall to rock wall. The walkable floor ends in front of them, at about (560,853), and the brief lists the ground behind, (448,817) to (560,872), as floor no path reaches. The older handoff d7-way-closed says nothing bars the way earlier; these rocks do. Right, by E-11 and the remark gone-exit-d7: a natural wall closes the way along the east side of the rocks, from wall-tccfd0 at about (561,858) by about (559,853) to wall-td1b43 at about (568,847). West of it floor-1 and the parts of wall-tccfd0 and wall-td1b43 go, with nothing paler in their place. The game map still draws the way to about x 460, but it is the event's closing that counts here. Also in: D-6."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 40/0, Dynamis - Buburimu (third loop)

One new finding, medium, for the cartographer: the way at D-7 is drawn some 110 px past the new rocks that close it. My last review let this stand; that was wrong. The rest stands.

## What I am unsure of

- **The tunnel at F-6.** The walkable data ends at its mouth, about (763,728), and the brief lists the ground inside as floor no path reaches. In 3D the mouth is open and the new rocks leave a gap to it, so I found nothing that stops a player and let the tunnel stand. A barrier that the models do not show would not be seen here. If there is one, the tunnel goes and the wall closes the mouth. An editor who knows the zone can settle it.
- **The sea cave at K-6.** The walkable data has only a small piece at its mouth, not joined to the beach. In 3D the cave is open, so it stays as drawn.
- **The low fence at I-9, about (1151,1105).** It stands across the way, but the walkable data runs through it, so the way stays open to y 1216. If the fence stops a player, the way ends there.

## What the tools flag and I let stand

- reach, doors, labels, leaders, decor-check: nothing but what the approved original has too.
- lint: 29 loose ends, all in the original too.
- drops: 61 with no line are listed as not in the original. I read the list, but did not crop them one by one. Those in the open are at places where the game does not differ and the drawing is the original's; those at F-6, about (760,749) and (767,751), are the sides of single rocks.
""")
