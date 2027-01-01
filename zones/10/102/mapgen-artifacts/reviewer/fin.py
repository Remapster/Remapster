import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A small battlefield entrance: one hall from the exit to Pso'Xja down to a square chamber with a raised stone platform. Walls, stairs, ledges, exit and name are right and easy to read. Only a small gap in the platform's shadow is left, for compose."
d['coverage']['H-12']+=" The shadow at the foot of its north side breaks off at both corners, see the finding."
d['new']=[{"role":"compose","cell":"H-12/a1","box":[960,1480,1088,1520],"ids":["ledge-1","ledge-tdeb31","ledge-t95b64"],"severity":"low","category":"design","title":"The platform's shadow breaks off at its two north corners",
"text":"The shadow on the lower floor is even along the west, south and east sides of the platform and beside its stairs, but it has light patches right at the foot of the north side, at about px 985,1500 and 1063,1500, and stops short round the corners at 975,1504 and 1073,1504. The height map has a round post at each of these corners, level with the platform's top, which the drawing leaves out on purpose (W-07); this is probably why the height just outside the line counts as high ground. Right is one soft shadow that runs on round both corners along the drawn ledge (H-06). The lines themselves are right."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 10/102, The Shrouded Maw

All 13 drawn cells looked at. One low finding, for compose. lint, reach, doors, drops, labels, leaders and decor-check are clear.

## Routes

- Exit to Pso'Xja to the chamber (H-7, H-8, H-9, H-10, H-11): the arrow and name show the way out, the stairs and the hall are open all the way. Nothing raised.
- Chamber to the top of the platform (H-11, H-12): the stairs from the north are the only opening in the ledge, and they read as the way up. Nothing raised.
- Round the platform (G-11, G-12, G-13, H-13, I-13, I-12, I-11): open floor on all sides, the chamber is closed. Raised: the shadow breaks off at the platform's two north corners (low, compose).

There is no game map to lay beside it.

## Judged handoffs

- upper-hall-left-out: agreed. The exit lies on the lower stairs, and E-02 asks only for a short way past it. In 3D the big door at y 576 stands shut.
- pillars-left-out and platform-posts: agreed, they stand out less than W-07 asks for.
- platform-ledge: agreed, no red arrow, as the stairs lead back up (E-09).

## Unsure

- Whether the hall north of the exit should show, with the big door, is the editors' choice.
- The two ledge ends beside the foot of the platform stairs are cut square. I read them as the two sides of an opening, which stay wide (W-10); read as a ledge that a stair only runs beside, they would narrow to a point.
- The line under the title, "Map #3 - West Entrance", comes from the zone's data. Nothing in this folder lets me check it.
""")
