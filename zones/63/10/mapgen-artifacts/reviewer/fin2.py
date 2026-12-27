import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"I-10":"unchanged, the ring is open","J-10":"unchanged, the ring is open"})
d['summary']="All 19 lava pools now have a closed wall line with the floor cut out and ochre right up to it, so F001 is fixed. Every way and all three passages stay open. One low finding is left: the openings onto the rocks inside the five large pools are drawn too narrow."
d['changes']=[{"id":"F001","status":"fixed","why":"wall-1 to wall-19 are closed wall lines on every pool, the floor is cut out inside them, the thin edges are gone and the ochre fill meets the lines. The rock in wall-13 stays floor. No way is closed by them. 63/2 and 63/4 cannot be seen from here, so the likeness to them was judged by the finding's words only."}]
d['new']=[{"role":"cartographer","cell":"H-8/b2","box":[987,984,997,996],"ids":["wall-3","wall-4","wall-8","wall-9","wall-11"],"severity":"low","category":"correctness",
"title":"The openings onto the rocks in the large lava pools are pinched",
"text":"The two joined rocks inside each large pool are floor that joins the hall through a gap between the tips of the pool's two arms. At wall-3 the height map has this gap from y 985.5 to 992.5 at x 993, 7 px wide. The drawn lines are 3 to 4 px apart there (993,989 to 994,992), so with the width of the ink 1 px or less is left and the rock reads as nearly shut off. reach lists the same gaps as closed by ink. The five pools are one shape, so it is the same at wall-4, wall-8, wall-9 and wall-11. Right: end the two arms a little earlier, so that their lines are about 7 px apart at the opening, the same on all five; the rest of the shape can stay. The fills of lava-1 to lava-5 then follow the new lines (decorator). Also in: I-8."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Unsure of')
r="""# Review r0 of map 63/10 (Lebros Cavern), after the zone review

F001 is fixed. One new low finding: the openings onto the rocks in the five large lava pools are pinched. All 19 cells were looked at again. lint, reach, doors, labels, leaders and decor-check are clean.

"""+r[i:]
a=r.index('- **Lava pools.**');b=r.index('- **Height tone.**')
r=r[:a]+"""- **Lava pools.** The game map draws none; they are right by the texture. Whether players can stand in them is not known. 63/2 and 63/4 cannot be seen from this sandbox, so whether the pools now look the same as there is for the zone review to say.
- **Small pools at the hall's walls.** They are drawn up to the cave wall, though 1 to 3 px of rock lie between in the data. That reads better than a sliver of floor, so I raised nothing. The tunnel mouths between them are about 7 px wide, as in the data, and look narrow with the heavier lines.
"""+r[b:]
open('out/report.md','w').write(r)
