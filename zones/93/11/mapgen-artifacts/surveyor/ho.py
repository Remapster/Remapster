import json
C,R,D="cartographer","reviewer","decorator"
b=lambda *x:{"box":list(x)}
H=[
("pool",[C,D,R],"The dark basin at the north end is the pool the game map draws in green. The 3D view shows no water surface, only the bed about 8 yalms down, so `extract water` finds none. The brief lists water here but says the game map shows plain ground; the game map does show green here. Draw it as water, not as floor or a pit. Its south shore is the wall line at the floor's edge.",b(249.5,231,264,238.5)),
("north-cleft",[C,R],"The black shape north of the pool is a flooded cleft in the rock, seen through a gap in the wall. It has no walkable floor. The traced lines in it are no walls of the map: the game map draws only a short tongue of green at its mouth, not the rock shape.",b(249,212,264,231.5)),
("north-ledges",[C,R],"Two small patches of floor in the north-east corner by the pool, 3 to 6 yalms up, are rock shelves cut off from the cavern floor. They show in the trim, but the game map draws nothing of its own for them.",b(258,231.5,266,234.5)),
("west-passage",[C,R],"A rock door (kn_dr_rock_h) stands across the west tunnel where it goes on to 93/10. The trim removes it, so the way is open there. The game map draws the tunnel's end closed; the zone's geometry shows the tunnel going on.",b(230,254.5,234,257)),
("south-passage",[C,R],"The south tunnel goes on to 93/14. A rock door stands there too, but it is not in this map's data, so the trim shows a plain cut edge. The brief gives this passage at px (1056, 1152), the west tunnel's at px (928, 1024): both are the middle of the cut.",b(262,284,266,288.2)),
("rubble-heap",[C,R],"The dark patch in the south of the cavern is a heap of rubble up to 3.7 yalms high, about 7 by 7 map units. It is solid, so the floor data has a hole in it. The trim keeps it whole; the game map does not draw it. The open line traced on it is only part of its foot.",b(253.8,254.3,260.7,261.2)),
("removed-props",[R],"Removed: the rock ceiling, the timber props and lamps in the three tunnels, and a wooden scaffold at (260.6, 244.4). The game map draws none of them, and floor runs on under each. The trim removes no shape the game map draws.",b(230,240,286,288)),
("wall-gap",[C],"The traced wall has a gap on the south side of the south tunnel. The rock wall is unbroken there: close the line.",b(251.5,281,259,282.5)),
("natural-rock",[C],"All walls here are cave rock, though the tracer marks some of its lines as built.",b(230,231,286,288)),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in H],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 93/11, Ruhotz Silvermines, round r0

One trim, `cave`. The mine has one level: a cavern with a pool, three tunnels and an east chamber.

Cover passes: 99.1% of the trim's target is visible, 99.0% of all floor. "Floor no picture shows" lists nothing.

## What the trim does

- **Cut** 2 yalms over the floor: the rock ceiling. At 3 yalms the cover also passed (98.3%), but strips of ceiling stayed along the tunnel walls.
- **Dropped**: the timber props and lamps in the tunnels, the wooden scaffold in the cavern, and the rock door at the west passage. Floor runs on under all of them.
- **Kept whole**: the rubble heap in the south of the cavern and one boulder, which the cut would slice. The heap accounts for most of the floor still hidden.
- **Not floor**: the scaffold's platform, the tops of the props and the fence, and folds of the tunnel ceiling, 4 to 6 yalms up. These are all of the brief's level 1, and the parts of the same things that the data counts as level 0. While they counted as floor, the cut left the ceiling round them standing.

The wall lines were previewed with the default settings. They follow the tunnels, the cavern and the chamber. `waist_yalm` 2 changed almost nothing, so no setting is saved.

## Remarks and findings

None this round.

## Unsure

- **Pool**: the data shows no water surface. That it is water rests on the game map's green and the brief's water entry.
- **West passage**: the game map draws both tunnel ends closed. I removed the rock door because the brief lists a passage there and the tunnel goes on in the zone's geometry. I did not find out when the door opens.
- **North-east shelves**: two small patches the data counts as floor. I saw no way up to them, but left them in the count.
""")
