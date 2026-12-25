import json,re
s=open('scratch/build.py').read(); want=eval(re.search(r'want=(\[.*?\])\n',s).group(1))
B=lambda *b:{"box":list(b)}
H=[dict(id="pits",**{"for":["decorator","reviewer"]},text="The small closed outlines in the halls are pits, 2 to 5 yalms deep: drops, not rocks or water, though the brief lists many as water. The floor runs on under them. Narrow L-shaped pits are drawn as one simple rounded shape. Pits by a cave wall stand free of it: the wall follows the rock, so the strip behind the pit is floor.",applies_to=B(700,470,1380,1240)),
dict(id="pools",**{"for":["decorator","reviewer"]},text="Three green pools fill their corridor from wall to wall. The floor is cut out there and needs water; draw it up to both walls. The walkable floor has a gap at each, but it goes on behind them.",applies_to=B(936,980,1236,1076)),
dict(id="pool-east-loop",**{"for":["decorator","reviewer"]},text="The pool on the way between the east hall and the southeast hall. The game map draws this way as open, so no wall crosses it.",applies_to=B(1204,980,1228,1004)),
dict(id="exit-cut",**{"for":["decorator","reviewer"]},text="The map's floor ends at the zone line, y 1427. The tunnel south of it is the way out, in context.",applies_to=B(905,1415,950,1497)),
dict(id="shells",**{"for":["decorator","reviewer"]},text="No wall lines are drawn for the giant shells, fossils and bones, or for the small holes in five round shells at (1085,511), (818,779), (1233,707), (733,1051) and (1075,1074). The drops check names some of them.",applies_to=B(700,470,1380,1240)),
dict(id="entry-slabs",**{"for":["reviewer"]},text="The traced line runs round a rock slab west of the entry tunnel; the wall is drawn along the tunnel floor instead.",applies_to=B(975,1245,1012,1295))]
for i,t,b in (("end-cave-northwest","Nobody reaches this cave: it lies on a cliff about 5 yalms high, the solid line across the corridor. Not on the game map.",(740,610,812,690)),
("end-cave-southeast","Nobody reaches this cave: it lies on a cliff about 5 yalms high, the solid line across the corridor. Not on the game map.",(1298,1122,1372,1194)),
("dead-end-north","Nobody reaches this short corridor: a pit about 8 yalms deep fills its mouth, between the two lines across. Not on the game map.",(940,596,994,626)),
("dead-end-east","Nobody reaches this short corridor: a pit about 8 yalms deep fills its mouth, between the two lines across. Not on the game map.",(1246,718,1302,750))):
    H.append(dict(id=i,**{"for":["decorator","reviewer"]},text=t,applies_to=B(*b),meant=True))
for x,y in want: H.append(dict(id=f"pit-{x}-{y}",**{"for":["reviewer"]},text="A pit, closed on purpose; see pits.",applies_to=B(x-16,y-16,x+16,y+16),meant=True))
for n,b in (("pool-west",(934,1040,970,1076)),("pool-north",(1098,998,1132,1034))): H.append(dict(id="behind-"+n,**{"for":["reviewer"]},text="Floor behind a pool that fills the corridor; the water joins the two parts.",applies_to=B(*b),meant=True))
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Labyrinth of Onzozo, round r0

First drawing. There were no remarks and no findings.

## What I did

- Drew the whole cave as natural ground: one floor, walls in 17 areas. The wall follows the edge of the cave floor in the height map, simplified. Where it runs along a traced line, it keeps that line's id.
- At pits beside a wall the traced lines turn round the pit. I drew the wall behind the pit and the pit as its own outline, so the halls keep their round shape, as on the game map.
- Drew 41 pits as closed ledges, and one more across the mouth of each of the two short dead ends. They are measured in the height map.
- Drew the two end caves and two short corridors nobody reaches, with lines at half opacity. They are not on the game map.
- Cut the floor at the three pools, wall to wall.
- The floor ends at the zone line; the tunnel past it is the way out.

## Left out on purpose

- Rock slabs beside the entry tunnel and beside the tunnel north of the great hall: they lie outside the wall.
- Shells, fossils and bones, and the small holes in five round shells.

## Unsure

- Whether 41 pits are too many for the look of the map: the game map draws none. They are real drops of more than 1 yalm.
- Whether players can walk through the pool on the east loop, at (1217, 992). The walkable floor has a gap there; the game map draws the way as open.
- The game map draws the northern part smaller and further south than the data does. I followed the data.
""")
