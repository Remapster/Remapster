import json
p='out/trim.json';d=json.load(open(p));o=d['trims'][0]['ops']
o[1]['why']="not part of the map: the towers and rock faces in the void south of the arcades, a backdrop seen through the arches; no way leads there and the game map leaves them out"
o[2]={"op":"drop","names":["ar_kaite00","ar_kaite01","ar_tou00","ar_tou02"],"why":"removes that backdrop: rock faces (ar_kaite) and towers (ar_tou)"}
json.dump(d,open(p,'w'),indent=1)
B=lambda *b:{"box":list(b)}
A=["cartographer","reviewer"]
W=[200,303,248,326];E=[264,303,312,326]
h=[
("backdrop-removed",A,"The four long rock faces and the 27 towers south of the arcades are removed. They are a backdrop in the void, seen through the arches; the data counts their tops as walkable, but no way leads there and the game map does not draw them. Draw nothing there, although brief.md and walkable.geojson list them as floor.",B(193,315,318,370)),
("upper-pieces-not-floor",A,"Every piece the brief lists on levels 1 to 3 is a wall cornice, an arch top, a column top, a ceiling ledge or part of a tower. None is a floor or a bridge, also P8, P9, P12 and P17, which the brief says cross the floor: they are the cornices 9 yalms up round the four halls. The map has one level; no walls-hidden is needed for them.",B(206,206,306,326)),
("lower-terrace-west",A,"South end of the southwest hall. The hall floor (0) runs out in a round-ended platform; round it, 4.5 yalms lower, lies a terrace that reaches to the arcade. The platform's edge is a drop. The game map draws only the outer outline, not this edge.",B(207,302,241,319)),
("lower-terrace-east",A,"South end of the southeast hall: the same as lower-terrace-west, 64 map units further east.",B(271,302,305,319)),
("arcade-edge-west",A,"The walkable floor ends at the arcade, about y 318 at its middle. The paved strip behind the arches, its pointed ends at x 201 and 247, and the grey roof edge down to y 325 are outside the floor. The wall lines in the preview along the pointed ends and the two outer arcs belong to that outside; the game map ends in one arc at the arcade, with a corner at each side near y 311.",B(*W)),
("arcade-edge-east",A,"The same as arcade-edge-west at the southeast hall; its pointed ends are at x 265 and 311.",B(*E)),
("corridor-joints",A,"The corridors narrow at each joint between two pieces to a doorway, and the wall lines there are broken or have short stubs. All these joints are open ways; four of them are the doors in the brief. The game map draws the corridors at one width.",B(220,220,292,292)),
("corridor-stairs",["decorator","reviewer"],"The four straight corridor pieces next to the crossing are stairs: they climb from 0 at the outer end to 4 at the crossing, whose middle platform is at 5.",B(233,233,279,279)),
("terrace-way-back",["decorator","reviewer"],"I found no stairs or ramp between the halls and the lower terraces, only the 4.5 yalm drop. Whether people can get back up is not settled by the data I have.",B(207,302,305,319)),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in h],open('out/handoff.json','w'),indent=1)
