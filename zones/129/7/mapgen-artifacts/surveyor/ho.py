import json
q=lambda pts:" ".join(f"{round(x*4)},{round(y*4)}" for x,y in pts)
north=[(243.5,257.7),(248,256.7),(256.5,256.8),(258,257.5),(259.5,257.5),(260,256.7),(263,256.7),(265,258.2),(266.5,259.5),(266.3,261),(264.8,261.7),(263.2,264.8),(263.3,267)]
sw=[(255,270.3),(252,267.5),(250.8,266.2),(249.5,266),(247.5,264.2),(245,264)]
wall=[(282,251),(284,250.5),(289.5,250.1),(290.5,250.2),(291.2,250.4),(291.9,251.2),(292,252),(292.7,252.8),(293.2,253.6),(293.6,253.9),(293.7,254.4),(293.7,256)]
C,R="cartographer","reviewer"
H=[
("plateau",[C,"decorator",R],"The middle of the main chamber is a rock plateau, top about 3 to 4.5 yalm over the floor round it. All of it is floor, and the game map does not draw it. People get up by two ramps: from the west (px x 972 to 994, y 1031 to 1042) and from the south (px x 1029 to 1039, y 1066 to 1081). Everywhere else its edge is a drop. The traced lines give only parts of that edge. Read from the height map, about 1 px of doubt: north and east side "+q(north)+"; south-west side "+q(sw)+"; short south-east side 1049,1072 1040,1081. Leave the feet of both ramps open.",[242,256,268,271]),
("east-wall-gap",[C],"The wall lines have no line for the south side of the way to the east chamber and the chamber's south-west side, and no tracing setting I tried brings it. The wall is there. Its edge in the texture, px: "+q(wall)+". The last point is the passage to 129/10, which stays open.",[281,249,295,256]),
("shelves",[C,R],"Rock shelves (kai_w04_h, kai_w04b_h) stick out of the wall of the east chamber, 5 to 8 yalm up. Nobody can climb to them, so they are marked as not floor and removed, although the walkable data counts them as reached floor. Do not draw piece P2 of the brief (px 1188,980 to 1200,997) as a bridge: it is the top of one of them. walkable.geojson still has the shelves, with square corners outside the chamber: take the chamber's round edge from the texture, as on the game map.",[294,241,303.5,251.5]),
("pillars",[C,R],"Three natural rock pillars stand on the floor: 241,255, 294,247 and 297,249 (map units), about 2 to 3 map units wide. The cut leaves their feet, the upper stones are gone, and their tops are not floor. The game map does not draw them.",None),
("plateau-rocks",[C],"Two small round shapes on the plateau, at 264,260 and 250,264 (map units), are rock columns about 1.5 map units wide, cut off by the trim, so that one looks into them. They are solid rock: not holes and not rooms. The game map does not draw them.",[249,259,265,265]),
("passages",[C,R],"All five ways end at a door to another map of the zone. The game map draws their ends closed and rounded; the data ends straight at the door.",None),
("trim-removes",[R],"The trim removes no shape the game map draws: only the roof, the upper stones of the pillars and the shelves in the east chamber.",None)]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":{"box":b}} if b else {})) for i,f,t,b in H],open("out/handoff.json","w"),indent=1)
