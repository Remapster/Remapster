import json
def h(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":b}
    return d
C,D,R="cartographer","decorator","reviewer"
json.dump([
h("one-floor",[C,R],"The whole map is one floor in one trim. The upper-level pieces the brief lists, also those marked as crossing the floor (P273, P263, P268, P274, P275, P620, P621, P637), are roots, branches, rock lips and ceiling rock over the tunnels: no bridges. Draw no floor-L1 bar and no dashed walls for them."),
h("round-chamber-floor",[C,D,R],"The dark middle of the round chamber has a water flag in the data, but it shows plain mossy ground in 3D, level with the rim (-8.3 against -8.4 yalm), and the game map shows plain ground. The floor files leave the middle out and call it unreached: draw the chamber as one whole floor, no water. The small strip near (189, 260) is the foot of a tree root.",[183,247,201,265]),
h("pool-cave",[C,D,R],"The dead-end cave has a real pool in its west part, about 1.5 to 3 yalm under the bank; the game map colours it as water too. The ground runs along its east side. The trim takes away the rock and roots over it.",[162,261,172,270]),
h("small-cave-shelves",[C],"Four small caves have a low rock shelf along one wall, about 2 yalm over the floor, with mushrooms on it. The shelf is visible floor in the trim, and its front edge is a real small drop. The rock lip on the wall behind it is no floor.",[227,244,333,280]),
h("chambers-linked",[C,R],"The north-east chamber and the round east chamber are joined by a short open way here: in the data the floor runs through and one sees through it in 3D. The game map draws the two chambers apart. The geometry shows no door; whether the game closes the way with one is not known from it.",[354,243,363,252]),
h("cut-ends",[C,D,R],"Straight ends of the floor are where the data was cut, not walls: the passages at (136, 256), (160, 296), (192, 296), (240, 280), (248, 288), (296, 320), and the ends of the three exit tunnels at (306, 199), (213, 215), (272, 328). The game map does not draw the six passages."),
h("pillars",[C,R],"Stone pillars and stumps stand in the two large eastern chambers and the round east chamber. The trim cuts them low, so they show as small rings; the closed wall line near (345, 217) is one of them, not a wall. The game map draws none.",[326,213,374,263]),
],open('out/handoff.json','w'),indent=1)
open('out/replies.json','w').write('[]\n')
open('out/report.md','w').write('''# Survey of Aydeewa Subterrane, 68/2, round r0

One trim, `cave`: every tunnel and chamber lies on one floor, and no way runs over another.

- **Cut**: everything more than 2.5 yalm over the floor, which is rock ceiling, roots and branches.
- **Not floor**: 23 boxes with a low height, for roots, rock lips and ceiling rock that the data counts as floor. Each starts above the real floor beneath it, as read from the height picture. The largest groups were looked at in 3D, not each of the about 200 pieces.
- **Cover**: 99.8% of the target, 99.0% of all floor. No patch of 20 square map units or more is missing.
- **Wall lines**: 25 lines, clean with the default settings. One small loop, at (345, 217), is a pillar.
- **Feedback and findings**: none this round.

The trim removes no shape that the game map draws.

## Unsure

- Round chamber (192, 256): the data flags water in the middle. The 3D view and the game map show plain ground, so the handoff says floor.
- North-east and east chambers, at (358, 247): open to each other in the data, apart on the game map. A door the geometry does not show is possible.
- Small caves: the shelf about 2 yalm up is kept as floor. Whether players can get onto it is not known.
''')
