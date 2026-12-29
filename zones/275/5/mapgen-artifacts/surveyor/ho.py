import json
c=["cartographer","reviewer"]
def e(i,t,b,f=c): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
L=[
e("one-trim","One trim, 'halls', shows all the floor. The levels L1 and L2 of the data are only tops of pillars, door heads, beams and walls: no bridge and no upper way lies over the floor, so nothing belongs in floor-L1 or walls-hidden. This includes P1, P29, P32, P37 and P38, which the brief lists as crossing the floor.",[193,170,290,314]),
e("plinth-ends","Thin strips stick out of the two halls past their corners. They are the ends of the walls' plinths, behind the walls: no floor. They still show in the pictures and have wall lines. Leave them out. The game map does not draw them. Large hall: at (251,187), (275,187), (251,210), (275,210), (246,235), (277,235). West hall: at (198,259), (227,257), (203,288), (227,288).",[193,185,279,293]),
e("ramp","In the large hall a ramp, x 257 to 269, climbs north from the floor at 160 (from y about 223) to the floor at 170 (y about 212). On both sides of it a terrace at 168 to 170 drops to the ramp; the lines at the drops are real. The game map draws the hall as a plain rectangle without them.",[253,203,273,224]),
e("corner-blocks","At the ramp's foot the corners (250..256, 223..230) and (270..276, 223..230) are solid blocks, about 6 yalms high, with a slanting face from about (256,223) to (250,230), and its mirror from (270,223) to (276,230). The trim cuts them open, so the picture shows floor inside them that nobody can reach. The hall's edge is the slanting face. The preview has its line in the east only: draw it in the west too.",[249,222,277,231]),
e("wall-bumps","The small diamonds at (253,216), (273,216) and (263,236), and the short strokes at the middle of the west hall's four walls, are the feet of wall ornaments and buttresses, not niches or rooms.",[201,214,275,285]),
e("open-ends","The way goes on to other maps of the zone at (239,189) to 275/1, (287,173) to 275/2, (271,237) to 275/2, (207,257) and (201,279) to 275/4, (229,311) to 275/8, and (268,295) to 275/0. The preview closes some with a line, among them (239,189), (268,295) and (271,237): leave each open. The game map draws all of them closed. The brief places _pm3 and _pm4 at the first and third of these, without a warning. At (268,295) the zone's geometry has a gate and nothing behind it.",[200,172,289,313],["cartographer","decorator","reviewer"]),
e("game-map-offset","The game map lies about 2 to 3 map units east and 1 to 3 south of the data, by eye. Take positions from the data.",[193,170,290,314]),
e("removed","The trim removes ceilings, door heads, pillars, beams and wall ledges. The game map draws none of them.",[193,170,290,314],["reviewer"]),
]
json.dump(L,open('out/handoff.json','w'),indent=1)
