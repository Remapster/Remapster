import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['E-7']+="; the drops listed along the plateau's edge (601,880) are the foot of the bank, beside the drawn line"
d['coverage']['E-8']+="; the drops listed at 639,1018 and 649,1021 are the foot of the bank beside wall-2"
d['coverage']['M-9']+="; the drops listed there are the low banks inside the drawn sides"
d['new']=[
{"role":"compose","cell":"E-7/c3","box":[557,876,720,1045],"ids":["floor-1"],"severity":"medium","category":"design","title":"The floor's shading shows a pattern like a circuit board",
"text":"The plateau is almost flat (about 21 yalms), but its shading draws many thin stepped lines, straight and at 45 degrees, in nested contours. They look like the steps of the height data and like paths or ledges that are not there. The style guide asks for an even tone on flat floor and for a map that does not look like a scan. Right: an even tone here, with soft light only on real slopes. Also in: D-7, D-8, E-8, F-7, and fainter in the halls, G-9, H-8, H-9, J-9, J-10."},
{"role":"cartographer","cell":"I-8/a4","box":[1088,1058,1112,1078],"ids":["wall-8"],"severity":"low","category":"readability","title":"wall-8 makes a small loop beside the crystal",
"text":"Between 1089,1063 and 1111,1077 wall-8 comes out from under the north edge of crystal-west-hall and goes back in, which leaves a sliver of floor about 5 px wide in a loop of ink. It reads as a blot, not as a wall. Right: let these few points of wall-8 run under the crystal (its north edge passes about 1104,1075), so that only the crystal's edge shows there. The rest of wall-8 is right."},
{"role":"compose","cell":"E-8/b3","box":[614,1038,628,1052],"ids":["wall-t102fb","wall-t03e93"],"severity":"low","category":"design","title":"The ink breaks where two wall lines meet",
"text":"wall-t102fb and wall-t03e93 share the end point 621,1045, but the uneven edge is made for each line alone: a thin split and a spur show there. Right: one unbroken stroke through a shared end point. Also in: K-9 at 1434,1195 (wall-td8fe2 and wall-tcd3f7, a step in the line) and G-9 at 875,1167 (the blunt start of wall-15 sticks out west of the way's line)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 127/0, Behemoth's Dominion

All 27 cells looked at. Three findings: one medium for `compose` (the pattern in the floor's shading), one low for `compose` (ink breaks where two wall lines meet), one low for the `cartographer` (`wall-8` makes a small loop beside the crystal).

## Unsure

- **High ground.** The game map sets it off with a darker tone and hatching. The style guide has no hatching and no tone for land nobody reaches, so it is an outline here and no finding. The plateau is harder to tell from the high ground than on the game map. The editors may want to decide on this.
- **Shading pattern.** I call it medium because it can be seen on the whole map at zoom 1, though faintly. I judge its cause (steps of the height data) from the look alone.
- **Walls of crystal.** Their ends are blunt, as in the texture map; the game map draws them pointed. I left this as it is, since shape comes from the data.

## Tool output that is no fault

- `lint`: the two loose ends (813,1279 and 906,1204) are where the game map leaves the high ground open.
- `reach`: the six islands are the two strips behind the crystal and the four low rocks. Players reach none of them.
- `drops`: I looked at the spots only in the pictures of the cells, not one by one. The listed ones beside walked floor are at most 3.1 yalms and lie along banks beside drawn lines.
- `decor-check`: the crystal and the rocks lie on their wall lines on purpose.
""")
