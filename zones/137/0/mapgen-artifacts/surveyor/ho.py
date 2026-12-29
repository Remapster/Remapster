import json
c,r=["cartographer"],["reviewer"]
H=[
("terrain-cut",c+r,"The field trim cuts everything more than 6 yalm over the floor. Blank ground beside the floor is high land nobody can reach (plateaus, cliff tops), not a hole in the data. The square patches of ground around the map are terrain tiles kept for the cliffs on them: their straight sides are tile seams, never walls.",None),
("plateau-crater",c+r,"The game map draws an oval crater on top of the plateau at I-7. The cut removes it with the plateau top; only a small patch of its bottom shows. It hides no floor and nobody reaches it. Take its shape from the game map.",[284,222,292,236]),
("outer-cliffs",c+r,"The game map draws cliffs around the field that the trim shows only in part: the tiles that also carry walkable floor are cut. Missing are pieces of the north cliff where the north way passes under it, of the bay round the northeast way, the small hill at F-8 south of the first terrace, and of the cliffs beside the southwest and south ways. They stand on high land over the floor. Take the missing pieces from the game map. The wall lines have none of the outer cliffs.",None),
("round-hill",c,"The two rings at H-6 are a round hill on the high land, drawn on the game map. Nobody reaches it and the wall lines do not have it.",[248,184,264,200]),
("tunnels",c+r,"Five ways end in a short tunnel in the rock with no zone line at its end: north, northeast, east, south and southwest. Players reach the floor in them. Their roofs are cut. The game map draws the ways and does not show the tunnels. A sixth is at F-7, see ledge-tunnel.",None),
("ledge-tunnel",c,"A short tunnel leads east from the north end of the ledge at F-7. It runs under rock; the cut shows it open.",[186,210,198,215]),
("west-terraces",c+r,"The west part climbs to the castle and is walkable, though the game map draws nothing west of about u 160. The long dark strips across it are deep crevices, not walls or water: draw both edges and no floor inside.",[128,205,182,276]),
("camp-walls",c,"The dark oblong shapes with teeth on the field are pieces of fortress wall with towers of rock at the ends, cut open 6 yalm over the ground. They are solid objects on the field, not rooms. The small rings beside them are rocks.",[190,230,268,284]),
("castle-gate",c+r,"The gate and the towers of Castle Zvahl Baileys [S] stood over the way west at the exit z3t2; they are cut so that the way shows. The dark strip is its floor. The game map draws neither.",[105,221,136,248]),
]
o=[]
for i,f,t,b in H:
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":b}
    o.append(d)
json.dump(o,open('out/handoff.json','w'),indent=1,ensure_ascii=False)

