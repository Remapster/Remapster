import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The sill into the round north-east hall now has its ledge and red arrow, and the banks in the big hall and the drop by the way to 68/2 have their lines. All ways are open and joined. What is left is for compose: one tone for the whole floor, and the arrow's light border that pales the lines beside it."
d['new']=[{"role":"compose","cell":"K-6/d2","box":[1434,752,1454,776],"ids":["one-way.round-hall","ledge-1","wall-te0102","wall-t8f886"],"severity":"low","category":"readability",
"title":"The one-way arrow's light border pales the ledge and the walls beside it",
"text":"In the neck between the big hall and the round north-east hall, about 12 px wide, the light border of one-way.round-hall lies over ledge-1 and over the walls on both sides, so the ledge and some 15 px of each wall are drawn washed out, while the lines round them are full brown. L-06 has the halo round a symbol take away fills but no line. Right: the border only lightens the floor, and ledge-1 and the walls keep their full colour, with the red arrow on top. The arrow's place and direction are right, and the decorator cannot make the stencil smaller, so nothing is to be moved."}]
d['changes']=[
{"id":"F004","status":"open","why":"Still so: the hall and the exit tunnel, 50 yalm apart in height, have the same colour in map.svg, and there is one tone shape. It waits for compose."},
{"id":"F005","status":"fixed","why":"ledge-1 runs from the west wall to the south corner of the neck and meets both. Measured across it, the floor falls from -33.15 to -34.98 yalm just at the line."},
{"id":"F006","status":"fixed","why":"The red arrow crosses ledge-1 to the north-east, from the big hall down into the round one; its tail and head lie on the floor of the right halls and the red touches no wall. That its light border pales the lines is a finding of its own, for compose."},
{"id":"F007","status":"fixed","why":"ledge-2 and ledge-3 follow the outer foot of the two banks, where the floor rises 1.5 to 2 yalm within about 1 yalm. They join the cave wall, and end open where the ground rises gently. One line on each bank is what was asked for."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 68/7, Aydeewa Subterrane

The three findings of the zone review are put right. Two findings are open, both for compose.

I had missed the sill into the round north-east hall in my first two reviews: `measure.py drops` listed two short pieces of it, and I put them down as folds at the cave wall. I had also called the drop by the way to 68/2 (ledge-4) a slope; on its west side it falls 1.5 to 3 yalm, so the line is right.

## What I am unsure of

- **The upper step of the two banks in the big hall** has no line. By the cartographer's measure it is 1.5 to 2 yalm too and steep in part. The zone review asked for one plain line, as on 68/4, so I left it at that.
- **The shelf in the small cave (H-8)** has no line. In the middle of its front it goes up in steps of about 1 yalm, right at the limit; at its ends it is steeper. I find it right without one.
- **One tone for all heights** (F004): that compose is the cause rests on the cartographer's tests, which I did not repeat.
- **The four columns in the big hall** are drawn by their size (W-08), though the game map has none.
- **The round cave at (832, 1248)** could be a shallow pool. The game map draws plain ground, so there is no finding.

I saw this map only. I did not compare the ledges and the arrow with those on 68/2, 68/3 and 68/4.
""")
