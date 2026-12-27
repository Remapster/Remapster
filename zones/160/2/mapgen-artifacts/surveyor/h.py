import json
c,d,r="cartographer","decorator","reviewer"
H=[
("high-tunnels",[c,d,r],"Three tunnels (passages to 160/6, 160/4 and 160/3) come out high in the wall of the south hall: their floor is at about -26, the hall's at -36. The slope between is a rock wall of some 9 yalms, too steep to walk by the data, so people can drop down and not climb back. The line across each mouth in the wall lines is that ledge: keep it. The drops look one way (a red arrow); the tunnels are not on the game map.",{"box":[187,304,293,400]}),
("ledge-north",[c],"Mouth of the tunnel to 160/6: ledge at about (285, 325) map units.",{"box":[279,318,289,330]}),
("ledge-west",[c],"Mouth of the tunnel to 160/4: ledge at about (198, 348) map units.",{"box":[193,342,204,352]}),
("ledge-south",[c],"Mouth of the tunnel to 160/3: ledge at about (230, 378) map units.",{"box":[225,373,236,383]}),
("no-upper-floor",[c,r],"The brief lists upper-level pieces that cross the floor. None is a bridge or a floor to walk on: they are hanging cloths and canopies, tops of standing stones, timbers and rock over tunnels, and the tops of the rock arches in the southeast chamber. Draw no bar on floor-L1 for them. The only floors at two heights are the three high tunnels, and they lie beside the hall, not over it.",None),
("round-chamber",[c,d,r],"The southeast chamber is one floor at -36: eight rock pillars in a ring, joined by arches overhead, with a walk around them and a stone lantern tower in the middle, at about (369, 399). The white holes are the pillars. The way goes through between them; the short lines from pillar to pillar in the wall lines are arches or low sills, not walls. The bars from the pillars to the outer wall are timbers.",{"box":[353,385,383,415]}),
("gate",[c,d],"A wooden gate (door _4g0) between rock and stone blocks at (160, 148), an opening about 3 map units wide. The game map ends south of it; the tunnel and the round chamber to the northwest are not on it.",{"box":[155,144,165,152]}),
("northwest-end",[c,d,r],"The exit to the Sacrificial Chamber is placed in the middle of the tunnel, at (124, 131), going west. The floor west of it, the round chamber and the short piece north of its doorway, stands in this map's data and is shown, but people may change zone before they reach it. At (96, 112) the data of the whole zone ends: a cut, not a wall.",{"box":[84,111,128,140]}),
("standing-stones",[c,d],"The small shapes in the halls are standing stones, some with lanterns, cut off 3 yalms over the floor. They are objects on the floor, not walls.",{"box":[200,228,310,405]}),
("missing-sides",[c],"The wall lines have gaps along tunnel sides, though the rock wall is there: the bend near (197, 205), the east side near (196, 300), the south side of the southeast tunnel near (335, 419) and the west side of the southeast chamber near (354, 400). Close them along the edge of the floor.",None),
("dark-patches",[c],"Dark squares in the texture are patches of another ground texture on the same floor. No edge, no hole.",{"box":[200,195,320,410]}),
("removed-shapes",[r],"The game map draws only walls and floor here, and the trim removes none of its shapes: gone are the cave roof, cloths and canopies, which it does not draw.",None),
]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":a} if a else {})) for i,f,t,a in H],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 160/2, Den of Rancor

## Trim

One trim, `cave`. The map has no walkable floor over other floor, so one picture shows it all.

- Cut 3 yalms over the floor: the cave roof and the tops of the walls.
- Dropped: cloths and canopies hanging from the roof. They hung low enough to stay after the cut.
- Not floor: the tops of those cloths, of the standing stones, of the rock over the gate, and of the rock ring and its arches in the southeast chamber. Without this the cut stood too high there and closed the arches.
- `waist_yalm` 0.6 instead of 1: 33 lines instead of 38 and 54 loose ends instead of 61, with more of the tunnel sides traced.

Cover: passed, 99.6 % of the target and of the whole floor visible. "Floor no picture shows" is empty.

## Remarks and findings

None on this map in this round.

## What the data shows and the game map does not

- Three tunnels that come out some 9 yalms up in the wall of the south hall.
- A gate in the northwest, and behind it a tunnel and a round chamber.
- A ring of eight pillars in the southeast chamber.

## Unsure

- Whether people reach the floor west of the exit to the Sacrificial Chamber (`northwest-end` in the handoff). It is shown.
- That the three high tunnels are one-way drops is read from the heights and the 3D view, not tried in the game (`high-tunnels`).
- Some tunnel sides still have no wall line (`missing-sides`).
- The tops of the rock over four tunnel mouths still count as floor. They hide nothing.
""")
