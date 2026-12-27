import json
w={
1:"the ring and its fill are gone, plain floor runs over the trap floor, and the tunnel's round end is dashed below it, as on maps 2, 6 and 8",
2:"both pits have their rim as a natural ledge that joins the cave's wall and is open at the gentler side, as on map 6",
3:"the rim is drawn on both sides of the gentler part and joins the cave's wall, as on maps 2 and 6",
4:"a ledge crosses the neck and goes round the bowl. It has no opening, unlike the other pits, but this bowl is steep on all sides, so that and the red arrow into it are right",
5:"all four plates have the inner ring, as on maps 3, 5 and 7",
6:"both stencils are gone",
7:"both rocks are closed natural outlines with no floor inside, as on map 1",
8:"the big rocks in all four caves are outlined, in the shape the texture has; the low ones stay out, as on map 1",
9:"the rocks named and the one at the crossing are outlined, and the ways round them stay open",
10:"the four rocks are outlined as on map 1",
11:"the four racks are there, two upright and two level. Beside map 1 they look the same: the same class for line and circles; the circles are 2 px in radius and 2.5 there, too little to see",
12:"the caved-in end is natural floor with an uneven wall, as on maps 1, 2 and 8",
13:"the hole has a natural edge, closed and filled to the line, as on map 7",
14:"floor and walls fade out at the west end, as at the east end of map 7's hall",
15:"the ways past both exits are solid and fade out",
16:"the ways past both exits are solid and fade out",
17:"the ways past both exits are solid and fade out"}
json.dump({"format":"remapster-review-delta/1",
"summary":"All 17 findings are fixed, and the eight maps now draw their sand pits, rocks, floor plates, holes and exits alike. The three passages are still open on both sides. One hairline seam at an exit of map 2 is left, for compose.",
"new":[{"map":"208/2","role":"compose","cell":"C-13","box":[367,1606,405,1612],"ids":["floor-1","floor-2"],"severity":"low","category":"design","title":"A faint line crosses the floor at the south-west exit","text":"Where floor-1 meets floor-2 (context) at y 1610, a band about 1.5 px high, from y 1608.5 to 1610, is a little darker than the floor on both sides, from wall to wall. The two shapes share that edge in the drawing, so it looks as if their fills overlap when the map is put together. The floor past an exit goes on without a seam (E-02). Right: one even tone across the join."}],
"changes":[{"id":f"F{k:03d}","status":"fixed","why":v} for k,v in w.items()]},open('out/review-delta.json','w'),indent=1)
