import json
def e(i,f,t,b,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
H=[
e('ends-at-exits',['decorator','reviewer','editor'],"Left out on purpose: the floor south of both exits to The Shrouded Maw. Each exit's trigger is wider than its corridor (38 px over 26 px), from wall to wall and at floor height, so nobody walks past it on this map. By E-02 the map ends at the exits, with 48 px of fading way beyond. Behind them the data has, in the west, stairs down (y 1097 to 1146), a corridor and a square hall (864,1248 to 928,1312); in the east, stairs down (y 1161 to 1210) and a short arm west (1120,1235 to 1165,1261) with an open arch into nothing. If an editor wants them drawn, the same drawing with them is in the cartographer's scratch/drawing-full.svg.",[860,1080,1182,1316]),
e('doorway-east-hall',['reviewer','editor'],"Does the wall between the east hall and the east corridor open in the game, at x 1146 to 1158, y 1018? A door frame stands on its south side with a full brick wall behind it, and the data lists no door, so it is drawn shut (E-01). But people who arrive from The Shrouded Maw at zi9j stand in this corridor, and with the wall shut they have no way on but back. That speaks for a hidden or one-way door. If so, cut the line there 12 px wide.",[1124,1010,1180,1138],meant=True),
e('lift-rift-hall',['decorator','reviewer','editor'],"No wall opens for the passage to 9/16: it is the lift @094 in the shaft over the middle of the rift hall. The data gives the lift's box a height of 50 yalms round -14.5, which reaches down to this floor, and _i9j stands at its north edge, in the open hall with no wall. Whether the lift comes down here in the game is not confirmed. The low steps round the middle can be walked and have no line; the four pillar feet are about 5 px wide and left out.",[966,966,1082,1082],meant=True),
e('warp-platform',['decorator','reviewer'],"A solid platform 2.5 yalms high; its edge is a ledge. Stairs lead up to it from the north, x 1018 to 1030, y 1130 to 1145. The two short lines beside them are the sides of the stairs, drawn only where the drop is over about 1 yalm; their north ends are free on purpose.",[1008,1128,1040,1174]),
e('stairs',['decorator'],"Stairs in the corridors, left as plain floor: north corridor, x 909 to 954 (down to the west) and x 1094 to 1139 (down to the east); west and east corridors, y 909 to 954 (down to the south). On the ways beyond the exits: west from y 1097, east from y 1161, both down to the south.",[883,883,1165,954]),
e('square-corners',['reviewer'],"The two north corners are square, as the floor is; the traced lines there follow the wall moulding. Pilasters about 1 yalm deep along the walls are left out (W-07). The two sides of the wall south of the east hall, 3 px apart, are one line.",[880,880,1180,1022]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: 9/105, round r0

No remarks and no findings to answer. The map has no game map, so shapes come from the texture and height maps and the 3D view.

## Drawn
- Built walls and laid floor throughout: north corridor, west corridor, rift hall, warp hall, east hall, east corridor.
- Gaps in the traced lines along the stairs are closed, and the stub lines at their ends are gone. The north corners are square.
- The warp platform is on floor-L1, with a ledge that is open at its stairs.

## Left out on purpose
- The floor south of both exits to The Shrouded Maw (handoff `ends-at-exits`). The triggers fill the corridors from wall to wall. This goes against the reachable data, which knows no exits, and is my reading of E-02. A version with that floor is in `scratch/drawing-full.svg`.
- Pilasters, pillar feet and the low steps round the rift.

## Unsure
- `doorway-east-hall`: drawn shut, but the arrival point south of it suggests that it opens. `svgq.py reach` therefore reports exit zi9i as cut off.
- `lift-rift-hall`: whether the lift to 9/16 comes down to this floor.
""")
