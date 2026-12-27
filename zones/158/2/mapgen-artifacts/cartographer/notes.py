import json
A=["decorator","reviewer"]
h=[
("ne-seam",A,"The line at x 1216 from the inner rim to the outer wall is a 12 yalm drop: the stairs end there at 172, over the chamber floor at 160. The way goes on west to 158/3 at that height, over this chamber's floor and the corridor mouth. No floor is drawn past it, as that would hide floor people walk on here. So the line is not a wall across the passage.",[1196,848,1240,892],0),
("ne-gamemap-line",A,"The game map has a line from the west wall to the inner circle at y 832 and closes the circle to the south. That is the turn of the stairs that belongs to 158/3. On this map the floor at y 832 is level, 160 on both sides, and is the foot of the stairs, so it is open.",[1158,808,1220,856],0),
("se-chamber",A,"The south-east chamber is not on the game map but its floor is in this map's data. No floor joins it to the hall: people come from 158/1 and leave to 158/3. The outline is closed on purpose.",[1156,1156,1276,1276],1),
("se-seam",A,"The line at x 1216 is a 12 yalm drop between the two ends of one turn. West of it, at 160, the way comes from 158/1, under the upper end; east of it, at 172, the way goes on to 158/3, over the lower end. Neither way on can be drawn without covering floor of this map.",[1196,1156,1236,1200],0),
("stair-wells",A,"The round middles of the two southern stairs are open wells with floor of 158/1 below, so they are marked as holes. A rim about 1.0 to 1.4 yalm high runs round them. Whether a player gets over it was not tested in the game. The game map shows plain floor there.",[812,1196,852,1236],0),
("stair-wells-se",A,"As stair-wells, for the south-east chamber.",[1196,1196,1236,1236],0),
("sw-way",A,"The stairs go on past the cut at y 1216 to 158/1, round to the south below the curved ledge. Their floor past the cut stops short of the ledge, so that it fades out before it. The ledge is the edge of the chamber floor at 160.",[772,1212,836,1276],0),
("stairs",["decorator"],"Stairs, left as plain floor. North-east: from 160 at the west (y 832) by north and east to 172 at the south (x 1216). South-west: from 160 at the north (x 832) down by north-west to 156 at the west (y 1216). South-east: from 160 at the north by west, south and east to 172 at the north. The treads run from the middle outwards.",[772,772,1276,1276],0),
("left-out",A,"Left out on purpose: the small pilasters along all walls, about 2.5 yalm deep, which the game map leaves out too; the eight thin pillars in the hall; the four rims at 175.4, which are the ceiling's and belong to 158/3.",[772,772,1276,1276],0)]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b},**({"meant":True} if m else {})} for i,f,t,b,m in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 158/2, round r0

No remarks and no findings were open.

## Drawn

- The hall with its eight bays, three corridors and four round chambers, as built walls in clean curves, like the game map, with position and size from the data.
- The corridors have their true width, about 29 px. The game map draws them narrower.
- The north-east stairs over their chamber, with the inner rim and the drop at their upper end.
- The south-west stairs, open where they go on to 158/1, with the curved ledge and the open well.
- The south-east chamber, which the game map does not have.

## Left out or changed on purpose

- Pilasters along the walls. They are slightly over the size W-07 lets go, but the game map draws smooth walls.
- Pillars in the hall and the four rims in its ceiling.
- The game map's lines at the north-east (y 832) and south-west (x 832) stairs: the floor there is level and people walk across.
- The ways on to 158/3 (north-east, south-east) and the south-east way from 158/1: they lie over or under floor of this map.
- All traced lines were redrawn as curves, so none keeps its id.

## Unsure

- The two wells are marked as holes (W-11). Floor of 158/1 lies below, but a rim of about 1.0 to 1.4 yalm runs round them. If nobody can get over it, the mark may be wrong.
- The lines at x 1216 in both eastern chambers stand where passages go on at another height. I ranked the drop (W-05) before the open passage (E-01).
- The south-east chamber stands alone. If the editors want the game map's composition strictly, it is the piece to discuss.
''')
