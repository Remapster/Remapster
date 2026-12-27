import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"H-10":"way from the west, the south warp end and the chamber all meet openly, walls on the data","I-10":"south wall of the south-east chamber is clean and follows the data"})
d['summary']="The cave is true to the data and close to the game map: walls join, both rock bridges and the ways below them read well, and every way is open. One thing is missing: at three crossings the upper way ends at an open ledge people can drop from, and the map shows a plain wall there."
d['new']=[{"role":"decorator","cell":"G-9/b2","box":[881,1110,903,1132],"ids":["wall-24","wall-25","wall-26"],"severity":"medium","category":"missing",
"title":"Three one-way drops have no red arrow",
"text":"wall-25 (G-9) stands on an open ledge, not in solid rock: the upper way at -30 ends there, 10 yalm above the lower way at -40. The handoff bends-that-touch says there is rock between and nobody can cross. In the 3D view that is not so: from the lower way you see over the bank into the upper way (`./mg view 273/2 0 --at 902,1132 --yaw 315 --height -38.5 --pitch 35 --of zone`), and from the upper edge at wall-24 you look down on the lower floor (`--at 1015,989 --yaw 225 --height -27.5 --pitch -45`). The game map draws these crossings open too. As drawn, a player takes them for walls and misses the way down. Also in: H-8 (wall-24, -30 down to -40) and H-9, at the edge of I-9 (wall-26, -40 down to -50). Right: the three lines stay, since nobody can climb back up, and each gets the red arrow of E-09 across it. The high side is north and west of wall-25 and wall-26, and north and east of wall-24; the head lies on the other side. The stencil is 112 px long and the ways are about 20 px wide, so straight across the diagonal its head would lie on rock. Turn it along a way that goes straight on over the edge, for instance from north to south, and keep the head off the walls. If it does not fit in its own size, say so in a handoff, so that the editors can decide on a smaller one."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 273/2, Woh Gates

One finding, medium, for the decorator: three one-way drops without a red arrow (wall-24, wall-25, wall-26). All 21 cells were looked at; the rest is clean.

## What I am unsure of

- **Can people really drop at the three ledges?** The 3D view shows them open, with the lower floor in sight. It shows only what is visible, not whether the game stops a player at the edge: the floor data was built with reach off. Someone who knows the zone, or a try in the game, can settle it. If the game stops them, the map is right as it is.
- **Does the red arrow fit?** It is 112 px long, and the tunnels are about 20 px wide. The style guide names no smaller size. This may need a word from the editors.
- **The two rock bridges** (G-8 and I-8) also have open edges, about 8 yalm over the chamber floor. I did not ask for arrows there: the solid edges and the dashed way below already read as a bridge.
- **Height tones.** The main levels lie at about -30, -40 and -50, but their tones hardly differ, as one step of tone is 15 yalm here. The style guide says that a map with little height hardly changes colour, so this is no finding.

## Checked and fine

- The narrow east end at J-8 ends in solid rock, in the 3D view of the whole zone and on the game map.
- lint, doors, labels, leaders and decor-check found nothing. reach lists the cave as one island, which is right: the brief has no exits.
- The drops still listed without a line are banks and root shelves at the foot of the cave walls.
- The map has no labels. The game map prints none, and there are no exits.
""")
