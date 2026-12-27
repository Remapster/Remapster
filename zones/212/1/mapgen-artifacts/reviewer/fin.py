import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the whole tunnel as the data has it: both exits and the passage to 212/2 are open, the walls join, the four pits are closed and filled, and the names stand where the game map prints them. The one finding is for compose: the floor has one tone over a climb of about 40 yalm."
d['coverage'].update({
 "E-10":"both walls run on evenly beside the tunnel, clean",
 "E-11":"the double bend keeps its width, no gap, clean",
 "D-11":"the exit to Cape Teriggan is open, its way fades out, the arrow starts just past it"})
d['new']=[{"role":"compose","cell":"L-7/a2","box":[1403,791,1513,1003],"ids":["tone.L0.b0"],"severity":"medium","category":"missing",
 "title":"The long climb to Valkurm Dunes has no height tone",
 "text":"The floor climbs from about 10 yalm in the chambers (the main floor) through 20 in K-8 and 30 in L-7 to about 50 at the Valkurm Dunes exit, but map.svg has one single tone shape, tone.L0.b0, over the whole floor, and the floor is #eac883 at every height. mg tone gives one step per 15 yalm above the main floor, so two or three steps would be due. By H-01 and H-02 a long ramp goes from shade to shade along its length: the tunnel should get lighter in flat shades from J-8 eastward to the exit. The likely cause is that the whole tunnel counts as one area between walls and so gets one tone. Also in: J-8, K-8, K-7, K-6."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 212/1, Gustav Tunnel

All 18 cells looked at. One finding, for compose; none for the surveyor, cartographer or decorator.

## Unsure of

- **Height tone.** The floor has one tone from about 10 to 50 yalm. The style guide (H-02) wants a long ramp to go from shade to shade. That compose treats the whole tunnel as one area is my reading of the single tone shape in map.svg; I did not see its code.
- **Survival guide marker** at (1433, 857). It lies 2 px inside the tunnel's west wall and may belong to the end chamber past the Valkurm Dunes exit, which is not drawn. Nobody has checked its height, so on the finished map the marker may seem to stand in the wall. No finding.
- **Drops.** The tool lists 63 drops beside walked floor without a line. By their places and heights they are the sloping foot of the rock, the small holes high in the rock and the undrawn end chambers. I compared them with the pictures of their cells, not one by one.
- **Pits.** Their rims follow the walkable floor and so reach up to about 10 px further into the chambers than the short lines of the game map. I took the cartographer's reason as good.
""")
