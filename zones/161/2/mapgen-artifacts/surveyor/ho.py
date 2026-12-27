import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C,R=["cartographer"],["cartographer","reviewer"]
json.dump([
e("no-outer-lines",R,"The wall lines have none along most outer and inner edges of the ring of halls, the cross ways and the side rooms, though walls stand there. Tracing settings and a higher cut did not bring them. Take these edges from the floor data (floor-L0); the walls are built and straight.",[210,194,286,302]),
e("ring-levels",R,"The ring is a raised middle at 24 yalm between two lower walks at 20. The step between them is a 4 yalm drop with a wavy top edge; the game map draws it as the inner line of the ring. Lines are missing on much of it: the height picture of the halls trim shows it.",[210,194,286,302]),
e("ring-underpasses",R,"Four underpasses at 20 join the two lower walks under the raised middle, at (248,216), (248,280), (280,232) and (280,264). The halls trim shows them open, the crossings trim shows the narrow bridge over each. The game map draws the bridges as two facing curves.",[245,213,283,283]),
e("west-hall-crossing",R,"Three floors lie over each other here: the way to the Keep at 24 (halls trim), the west hall's underpass at 38 (west-underpass trim) and the hall's raised middle at 42 (crossings trim). The west hall climbs from both ends to this point.",[210,245.5,222,250.5]),
e("middle-room-bridges",R,"Two bridges at 24 lead into the raised middle of this room, over the low walk at 19.5 around it. The halls trim takes them away to show the walk; the crossings trim shows them.",[233,246,247,250]),
e("tower-shafts",R,"The four round holes in the corner towers have no floor in this map's data. They are not cut by a trim. The game map draws them as circles. The markers drop_e to drop_h of the brief lie in them.",[218,202,278,294]),
e("side-rooms",C,"Two small side rooms at 20. Their short door ways to the ring are narrow, and the north one's hardly shows in the pictures: the way in is at x 263 to 265.",[260.5,221,267.5,275]),
e("east-slivers",C,"Two thin strips of floor at 27, apart from the rest, are pieces of the stairs at the cut to map 161/1. They are no walls and no rooms.",[289,241,291,255]),
e("removed-shapes",["reviewer"],"Removed in every trim: ceilings, arches and column tops. The game map draws none of them. What the game map draws and a trim removes, the ring's bridges, the two bridges of the middle room and the west hall over the way to the Keep, stands in the crossings trim.",[165,185,294,310]),
e("wall-ledges",["reviewer"],"Ledges 4 yalm up the walls, column tops and the upper side of ceilings are marked as not floor. Nobody can climb to them. The boxes along the walls are thin so that they do not touch the raised floor at the same height.",[210,194,286,302])],
open('out/handoff.json','w'),indent=1)
