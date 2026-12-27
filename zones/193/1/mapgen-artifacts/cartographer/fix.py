s=open('scratch/draw.py').read()
s=s.replace("(865,1108),(868,1124),(894,1126),(894,1109),(884,1104)","(865,1108),(876,1124),(890,1110),(884,1104)")
s=s.replace("(971,296),(969,296)])\nA+=ctx(5","(971,296),(969,296)]).replace(' d=',' data-covered=\"no\" d=')\nA+=ctx(5")
open('scratch/draw.py','w').write(s)
import json
b=lambda *a:{"box":list(a)}
D,R=["decorator","reviewer"],["reviewer"]
h=[
("north-pool",D,"The floor is cut out for the north pool. The water reaches the rock on its east side and fills the mouth of the tunnel to the east. People wade through it there (steps of about 0.5 yalm), so the gap in the floor between chamber and tunnel is water, not a closed way.",b(942,356,986,412)),
("north-pool-rock",R,"The tongue of rock that reaches into the pool from the east is in the data. The game map shows only a small dent there.",b(950,384,984,400)),
("middle-pool",D,"The floor is cut out for the middle pool, with its shallow west arm. The east wall stands at the outer rim of the rock: the bank between water and wall is only 2 to 3 px wide, so the water can run up to the wall.",b(914,872,984,920)),
("south-ledge",D,"A ledge right across the tunnel: about 4 yalm down from south to north, one way. It needs the red one-way arrow, pointing north (E-09). The game map does not draw it. No wall closes the way here by mistake.",b(846,1054,884,1074)),
("holes",D,"The four small closed lines in the south chambers are holes (data-hole). In the 3D view of the whole zone, looking down each, there is cave floor below. The game map does not draw them. No arrow (W-11).",b(898,1328,1022,1470)),
("pillars",D,"The three small closed lines are rock pillars, not holes. The game map does not draw them.",b(840,882,879,948)),
("ways-beyond",R,"The short ways past the five passages were read by eye from the 3D view of the whole zone, so their bends are true but their edges only to about 3 px.",b(850,510,1220,1155)),
("exit-solid",R,"The way past the exit is set to data-covered no: it is an open cave tunnel like the ones on the map, so its sides are solid as at the passages.",b(966,246,1002,298)),
("rough-steps",["decorator"],"The rippled rock in the tunnels near the passages is a stepped slope in natural rock, not a built stairway. I left it as plain floor.",b(984,1152,1066,1262)),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a) for i,f,t,a in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, cartographer, map 193/1, round r0

There were no remarks and no findings.

## Drawn

- Three separate cave parts, all natural ground. The walls are the traced lines, simplified by about 1 px, with their gaps closed.
- The ledge across the south tunnel of the middle cave, joined to both walls.
- Four holes in the south chambers. The 3D view shows cave floor under each of them.
- Three rock pillars in the middle cave.
- The floor is cut out for both pools.
- Short ways past the exit and the five passages.

## Moved or left out on purpose

- Small traced strokes round stalagmites and low banks are left out: `wall-t5a8e2`, `wall-te8ac6`, `wall-t49e88`, `wall-tbdb33`, `wall-tdef30`, `wall-te6cde`. `wall-t560f0` is part of the wall south of the north pool.
- The east wall of the middle pool moved from the shore to the rim of the rock. The bank between them is 2 to 3 px wide.
- The drawn tunnel past the exit stops about 40 px beyond the zone line. The data has more of it.
- The level 1 floor in the data is two scraps of rock, at about (1168, 478) and (845, 888). It is not drawn.
- The drops report still lists drops without a line. The ones I looked at are stalagmites and sloping banks at the foot of the walls. I did not look at each of the smaller ones.

## Unsure

- The edges of the ways past the passages are read by eye from the 3D view, most of all the south one to 193/2.
- I did not find out which map lies under the four holes.
- East of the south ledge a steep bank runs north along the wall, at about (875, 1049) to (874, 1060), up to 1.9 yalm high. I drew no line there, as it would lie beside the wall.
""")
