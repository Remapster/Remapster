import json
C,Rv,D="cartographer","reviewer","decorator"
H=[
("reach-off",[C,Rv],"The floor data of this map was built with reach off (frame.json): it holds every surface one could stand on, not what people can walk to. So levels 1 and 2 are nearly all roots and shelves on the cave walls, and nothing in the data proves that a surface is reached. The floor along the walls may lie a little high up the bank for the same reason.",None),
("only-two-bridges",[C,Rv],"Of the upper-level pieces in the brief only P14 and P15 are bridges. The others are roots and shelves on the walls, or banks along the upper bends of the crossings (P226, P227, P229), also where the brief says 'crosses the floor' (P103 to P112, P596 to P604 and the like). Draw no bars and no dashed walls for those.",None),
("notfloor",[Rv],"Surfaces 4 yalm and more over the floor of their cave are marked notfloor: shelves in the steep wall and roots on it. That takes 1282 of 7032 square map units out of the cover count; without it the trims show about 97%. Probed round the southern warp: the ground below stays in the count, only the high surfaces leave it.",None),
("bridges",[C,Rv],"A natural rock bridge crosses each of the two chambers, at -33, over a way at -41: north to south at 223,256 and west to east at 279,248. Trim tunnels shows bridge and ledges, trim under-bridges the floor that runs through below.",None),
("cut-ends",[C],"In under-bridges the four upper ways stop at a straight edge, near 226,247, 220,265, 270,245 and 288,251, and the wall lines close them there. That is the cut: no wall, no end of the way. Take those spots from tunnels.",None),
("walls-split",[C],"The wall lines of the two trims complete each other: a line both have is there once only (data-also). Use both sets together.",None),
("crossings",[C,Rv],"At 254,248, 223,280 and 271,280 the game map draws an open crossing. The data has two separate bends there that touch along a diagonal, 10 yalm apart in height (-30 beside -40; -40 beside -50 at 271,280), with rock between. The edge between them is a wall in the pictures, and the preview has no full line there.",None),
("bank-notches",[C],"Small bites in the edge at 243,228, 243,260, 211,267, 267,308 and 291,204, and ragged edges at the ramps 288,216, 206,281 and 304,248, come from the cuts. Run the wall line straight past them.",None),
("warps",[C,D],"The two round dead ends hold a warp crystal each, at 271.6,199.4 and 255.6,295.3. They have no opening in the rock: keep their walls closed.",None),
("east-end",[C,Rv],"The narrow end at 316,267 is where floor and rock end in the data. The brief lists no exit, so I cannot say if it leads on.",[309,259,319,270]),
("removed",[Rv],"Only rock roof, the upper parts of the walls and the roots on them are removed. No shape the game map draws is missing from tunnels; under-bridges leaves out the two bridges, which tunnels shows.",None)]
out=[]
for i,f,t,b in H:
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    out.append(d)
json.dump(out,open('out/handoff.json','w'),indent=1)
