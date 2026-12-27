import json
def r(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":b}
    return d
C,D,R="cartographer","decorator","reviewer"
json.dump([
r("two-trims",[C,R],"`caves` is the map as people see it, with the two rope bridges and the storehouse decks. `under-decks` is the same map without them, for the floor and lines below. Take only that from it."),
r("high-banks",[C,R],"Both big halls have two heights: ground at 4 to 8 with water at -1 in its pools, and high banks at about 15 where the tunnels come in. The wall lines show only bits of the edges of these banks; the game map draws them as walls. See `mg extract view --trim caves --kind depth`. In the west hall the banks are, in map units, about: west (194-210, 273-286), north-east (206-222, 257-270), north of the east pool (226-239, 274-290), south (209-223, 286-303). In the north-east hall: west (290-300, 225-239) and east (308-318, 225-239).",[193,209,320,304]),
r("rope-bridges",[C,D,R],"Two rope bridges at 13.1 over the low ground join the high banks: one north to south at x 208, y 267 to 277, one west to east at y 288, x 219 to 229. The game map draws both. The data has a trap door in the middle of each (_jkk at 208, 272 and _jkl at 224, 288): plain bridge floor.",[204,260,235,292]),
r("storehouse",[C,D,R],"In the storehouse two wooden decks at 19.2 (x 178-181.5 and 186.5-190, y 259-264) lie over floor at 15.4 to 16.9 behind bars. One stairway on the south side of each leads up (y 264-266). The small shapes on and under them are crates, chests and barrels, no walls. The game map shows the hall only.",[177,257,191,272]),
r("gates",[C],"Dark bars across the way are gates, no walls: an open one at (184, 272), closed ones, doors _jk8 at (190.5, 280) and _jk9 at (216, 305.5). Keep the way open at all three. The small rings beside them are gaps behind the gate frames. The gate frame at (256, 264), door _1kv, is an opening too.",[182,262,258,308]),
r("passage-ends",[C,R],"The tunnels go on to other maps at (184, 223), (232, 223) and (352, 248). The preview draws a line across the end at some of them: it is the end of the data; leave it open.",[180,220,353,252]),
r("rocks",[C],"Rings on the floor of the halls, as at (212, 254), (301, 218), (247, 287), (203, 291) and (308, 243), are standing rocks and columns, cut about 3 yalms over the ground. Low wrecks and planks in the pools are clutter."),
r("removed-shapes",[R],"Removed from the picture: the cave ceilings, with the bushes on the rock high in the halls. No floor is lost. The game map draws none of them. The halls get smaller by the slope of their rock walls: the edge is now the foot of the wall."),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 56/9, Periqia, r0

## Trims
- `caves`: the whole map. All that stands more than 3 yalms over the floor is cut: the cave ceilings. The two rope bridges and the storehouse decks stay.
- `under-decks`: the same map, also without the storehouse decks (cut at 18.6) and the two rope bridges, for the floor below them.
- Not floor: ledges and column tops above 23.5, and the tops of three tall rocks at 22. Nobody gets there.
- `waist_yalm` is 2 in both: the outlines of the halls come out more complete, with fewer loose ends in `caves`.

## Cover
COVER
What is still hidden lies mostly inside and under rocks, such as the rock piers of the bridges.

## Feedback and findings
None this round.

## Unsure
- The edges of the high banks in both halls have few wall lines. Other values of `waist_yalm`, `cliff_run_yalm`, `ignore_objects_sq_yalm` and `city_deepest_line_yalm` did not bring them. The cartographer must draw them from the heights (handoff `high-banks`).
- Whether people can get into the space under the storehouse decks: it is behind bars, but the data counts it as reached. It is shown.
- The brief says the game map has no water in the pools. The data has water at -1 there, and the game map a darker shape. The decorator should look at both.
""")
