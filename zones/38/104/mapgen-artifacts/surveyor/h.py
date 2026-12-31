import json
C,R="cartographer","reviewer"
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
h=[
e("five-areas",[C,R],"Five separate areas of natural ground, all at about height 0, one trim. No floor joins them in the data. Their edge is a drop into the open: no rock wall stands round them. The narrow tips are dead ends in the data; whether players are carried on from there is not in it.",[165,95,345,415]),
e("inner-lines-not-walls",[C],"The traced lines inside the areas on snow patches and paving are no walls: at the points I checked they follow the rim of the patch, where the ground steps less than 0.5 yalm. No tracing setting takes them out. Cut them. The outlines of the areas are right. Small closed lines on the snow are single snow mounds.",[176,130,316,280]),
e("ruin-walls",[C],"The ruin's real walls are thin and were NOT traced; the lines there follow the paving. Take the walls from the texturemap: from (238.4,355) south to (238.4,361) and west to (232,361); from (243.2,354) south to (243.2,361) and east to (251,361), with an arch between about 244.6 and 246.6; along x 245.6 from y 365 to 377; and in the south-west along x 231.2 from y 382 to 389. The small squares are free-standing pillars, open between them. People walk through between the walls. Map units.",[230,352,252,391]),
e("ruin-upper-parts",[R],"The cut takes the ruin's walls down to about 3 yalms and removes the beams and arches over its pillars: they hide the ground, and nobody gets onto their tops (7 to 11 yalms).",[230,352,252,391]),
]
for n,b in enumerate([[213,113,219,119],[325,161,331,167],[197,225,203,231],[309,225,315,231],[261,337,267,343]],1):
    h.append(e(f"pavilion-{n}",[C,R],"A small square stone ruin: a low paved step with four corner pillars and broken walls set diagonally. Its beams (top at 5.9 yalms) are cut away. The same thing stands once in each of the five areas: draw all five alike. It is no room.",b))
h+=[
e("rocks-and-snow",[C,R],"Grey rocks 7 to 9 yalms high stand on the ground in several areas; the cut leaves them as thin rings, such as at (293,176), (294,183) and (298,284). On the pale snow patches stand snow mounds, snowy firs and bare trunks, also cut. Their tops are marked as no floor.",[176,130,316,290]),
e("level-1-is-no-floor",[C,R],"All 16 pieces of level 1 (floor-L1) are tops of walls, beams and rocks with no way up. None is a bridge, also not P178, which the brief lists as crossing the floor. Draw no upper floor.",[165,95,345,415]),
e("platforms-removed",[C,R],"The trim removes bare platforms with pale blue pools at 20 and 40 yalms under the areas, and links at 8 yalms under. They have no floor data and hide nothing, but beside the areas they read as more ground. Those above the areas go with the cut. The land outside is empty.",[128,76,384,428]),
e("hole-west-area",[C],"The hole in the middle of this area is a real hole with a drop, its notch in the south-west too.",[188,250,212,272]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
