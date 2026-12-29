import json
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C=["cartographer","reviewer"]
json.dump([
h("strips-behind-walls",C,"Narrow strips of floor run on past the corners of the north-east hall at the hall's floor height: at (259,170) and (259,195) on its west side, (304,180) and (304,220) on the east, (260,205) and (275,220) on the slanted south-west side. In the 3D view the two seen from close by, (259,173) and (305,180), lie outside the hall's wall, with nothing beyond. The game map draws none of them. Close the hall's wall straight across them.",[256,166,309,223]),
h("strips-west-hall",C,"The west hall has the same kind of strips, at (195,300), (242,308) and (242,332). Judged by their shape and mesh, not looked at one by one. The game map draws a plain rectangle there.",[193,298,245,335]),
h("west-hall-corners",C,"In the west hall slanted wall blocks stand at (204,310) and (204,330). The picture shows a little floor at 160 yalm behind them; it is in the corner behind the block, not a way. A ramp climbs east through the middle, from 160 to about 168 yalm at u 207 to 211. The ledges on the blocks at 166, 175 and 178 yalm are no floor.",[200,306,218,334]),
h("sunken-part",C,"The south-west part of the north-east hall lies 10 yalm lower (180, the hall is 190). Its edge is the angled line from (262,202) to (278,202) to (278,218). Four slanted shapes at the edge, near (267,198), (275,198), (280,204) and (280,212), hide a little floor under them.",[262,192,282,218]),
h("no-bridges",C,"The brief lists P1, P2, P45, P46, P50 and P51 as pieces that cross the floor. None is a bridge: P1 and P2 are at 216 yalm, 26 over the hall, with nothing drawn there; the others are ledges on the wall blocks of the west hall. Small pieces such as P71 to P102 and P123 are tops of door heads and wall brackets. Draw none of them on the upper level.",[193,178,307,335]),
h("removed",["reviewer"],"The trim removes ceilings, door heads, beams and wall brackets. The game map draws none of these.",[160,161,318,335])
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 275/3, r0

## The trim

One trim, `halls`. The map is a chain of round rooms, corridors and two halls, and no way lies over another, so one trim shows all of it.

- One cut, 3 yalm over the floor, takes away ceilings, beams and door heads.
- The other operations say what is no floor: the tops of door heads and wall brackets, ledges on the wall blocks of the west hall, and two surfaces at 216 yalm over the north-east hall where nothing is drawn. They take 26 yalm high tops and the like out of the count, not ways people walk.

Cover: passed, 99.3 % of the floor shows. The four places it still lists are those two surfaces and two ledges in the west hall.

## Feedback and findings

None in this round.

## Unsure

- The strips of floor past the corners of both halls. The data counts them as reached, but the two seen in 3D lie outside the wall. They are left in the picture, and the handoff asks for the wall to close across them.
- The ledges in the west hall (166, 175 and 178 yalm). The data says players reach them. They are judged as no floor by their height over the hall, not by a way up that was traced.
- The small corners behind the slanted wall blocks of the west hall.
""")
