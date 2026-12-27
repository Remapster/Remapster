import json
H=[
("no-reached-floor",["coordinator","cartographer","reviewer"],"The data of this map has no reached floor: walkable.geojson is empty, there are no levels, and all 31751 square yalm count as 'floor no path reaches'. So extract cover cannot pass with any trim (target 0.0). It is not a part players cannot reach: the game map draws all of it and warp crystals stand in it. Draw it as normal floor with full lines, without data-unreached, unless the coordinator says otherwise.",None),
("walls-incomplete",["cartographer","reviewer"],"The wall lines are only fragments (57 lines in tunnels, 53 in under-bridges). Tried waist_yalm 1.5 with reach_yalm 5: not one line changed. Take the walls from the edge of the texture and height pictures of the trim tunnels. All walls are natural rock.",None),
("bridges",["cartographer","reviewer"],"A natural rock bridge crosses each of the two chambers, at -33, over a way at -41: north to south at 223,256 and west to east at 279,248. Trim tunnels shows bridge and ledges, trim under-bridges the floor that runs through below. The upper ways end in the under-bridges pictures at the box edge; that is the cut, no wall and no end of the way.",None),
("crossings",["cartographer","reviewer"],"At 254,248, 223,280 and 271,280 the game map draws an open crossing. The data has two separate bends there that touch along a diagonal, 10 yalm apart in height (-30 beside -40; -40 beside -50 at 271,280), with rock between. In the pictures they lie side by side: the edge between them is a wall, not a drop people can jump.",None),
("bank-notches",["cartographer"],"Small square bites in the edge at 243,228, 243,260, 211,267, 268,308 and 291,204 are the cut through a rock bank that rises about 4 yalm there. Run the wall line straight past them. The straight steps at the ramps 285,212, 209,276 and 301,252 come from the stepped cuts too.",None),
("warps",["cartographer","decorator"],"The two round dead ends hold a warp crystal each, at 271.6,199.4 and 255.6,295.3. They have no opening in the rock: keep their walls closed.",None),
("east-end",["cartographer","reviewer"],"The narrow end at 316,267 is where floor and rock end in the data. The brief lists no exit and no passage at all, so I cannot say if it leads on.",[309,259,319,270]),
("removed",["reviewer"],"Only rock roof, the upper parts of the walls and the roots on them are removed. No shape the game map draws is missing from the trim tunnels; under-bridges leaves out the two bridges, which tunnels shows.",None)]
out=[]
for i,f,t,b in H:
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    out.append(d)
json.dump(out,open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
