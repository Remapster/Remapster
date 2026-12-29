import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C,R="cartographer","reviewer"
json.dump([
e("two-chambers",[C,R],"Two chambers lie one above the other here: the upper floor at 22 to 27 yalms (level 1), the lower at -5 to -4 (level 0). The trim `upper` shows the upper one, `lower` the lower one; the rest of the map is the same in both. The tunnel from the north (232, 230 to 250) leads into the upper chamber only. In `lower` it ends at y 249.5 because the rest of it belongs to the upper chamber: that is no wall and no way into the lower one. The two tunnels on the east side, at (246, 249) and (247, 263), and the long hall to the west belong to the lower chamber.",[232,249,247,263]),
e("hole",[C,"decorator",R],"A hole in the floor of the upper chamber, about 5 map units wide: one sees the lower chamber through it. In `upper` the ground inside it is the lower floor, 27 yalms down. It is the only direct link between the two chambers.",[235,256,240,261]),
e("ice-taken-away",[C,"decorator",R],"Taken away in both trims, as they hide floor: two ice columns from floor to ceiling, at (212, 258) and (274, 260), and a frozen waterfall at (319, 320). The game map draws none of the three. The dark ground round the waterfall is floor, not water.",[208,254,324,324]),
e("ice-rims",[C,R],"The doorways at (224, 296) and (288, 312) had a rim of ice, taken away in both trims: the way runs through. The rim at (287, 248) stays in the picture, since some of the floor there is part of it. The wall line across its east end, at x 289, is not a wall: the passage to map 69/2 goes on there.",[221,245,292,315]),
e("ice-sheet",[C,"decorator"],"The pale blue sheet in the east of the north chamber is ice at the height of the floor, and people walk on it. It is no water.",[235,218,245,230]),
e("pillars",[C],"Three rock pillars from floor to ceiling leave a white gap in the picture, at (227, 254), (270, 284) and (307, 302). They are solid rock, not holes.",[225,252,309,304]),
e("shapes-removed",[R],"The trims remove no shape the game map draws: only ceilings, ice and, in `lower`, the upper chamber, which `upper` shows.",[180,195,340,330])
],open('out/handoff.json','w'),indent=1)
