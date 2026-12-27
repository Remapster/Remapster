import json
halls={"south-west":(192,384,"west","east"),"south-east":(320,384,"west","east"),"north":(256,144,"east","west"),"east":(384,240,"south","north"),"west":(128,240,"north","south")}
D={"west":(-1,0),"east":(1,0),"north":(0,-1),"south":(0,1)}
def armbox(x,y,d,a=14,b=40,w=6):
    dx,dy=D[d]
    xs=sorted((x+dx*a,x+dx*b)) if dx else (x-w,x+w)
    ys=sorted((y+dy*a,y+dy*b)) if dy else (y-w,y+w)
    return [xs[0],ys[0],xs[1],ys[1]]
H=[]
both=["cartographer","reviewer"]
H.append({"id":"second-arm-list","for":both+["decorator"],"text":"The game map draws two arms on each hall, opposite each other. The data has only one: "+", ".join(f"{n} hall {have}" for n,(x,y,no,have) in halls.items())+". Where the second would be there is neither floor nor geometry, in this map or in the rest of the zone; the hall's wall has a closed door plate there. No trim removes it. By F-04 no floor is drawn there."})
for n,(x,y,no,have) in halls.items():
    H.append({"id":f"no-second-arm-{n}","for":both,"text":f"{n} hall: the {no} arm of the game map has no floor in the data (see second-arm-list).","applies_to":{"box":armbox(x,y,no)}})
for n,(x,y,no,have) in halls.items():
    H.append({"id":f"middle-{n}","for":both,"text":"The middle of the hall: a low ring, four pillars at its corners and a device in the centre. The pictures show open pits and broken lattice inside and beside the ring, but the data has walkable floor over them at about 4 yalm: floor, not a hole. Removed here: the pillars above 2 yalm over the floor, the upper ring at 14 to 15 yalm and the stack of devices (up to 29 yalm). They hang over the middle and nobody can reach them, so they are not floor. The brief lists the ring as a level 1 piece that crosses the floor (P5 to P9): do not draw it as a bridge.","applies_to":{"box":[x-5,y-5,x+5,y+5]}})
H.append({"id":"moat","for":both,"text":"The dark band between the outer ring and the raised middle (about 2.7 yalm) is a sunken moat without walkable floor. Two short ramps cross it: on the north and south sides in the south-west, south-east and north halls, on the west and east sides in the west and east halls. The other two sides only have a bulge towards each other, no crossing."})
H.append({"id":"wall-lines-missing","for":["cartographer"],"text":"The wall lines leave out the four cut corners of each hall's outer wall and nearly the whole outline of the six-sided room at the end of each arm (only a few stray strokes inside it). Other tracing settings and higher cuts did not bring them. Take these outlines from the edge of the walkable floor. The strokes in the end rooms are lattice and ring, not walls. A line across the arm about 24 map units from the hall's centre is a door plate: the way is open there."})
H.append({"id":"doors","for":both,"text":"Black bars in the pictures are door plates. The two on each arm, at the hall and halfway along it, stand on the walkable way: openings. Those on the hall's other three sides have no floor behind them: the wall is closed there, with a shallow niche."})
H.append({"id":"outer-walls-cut","for":["reviewer"],"text":"The outer walls lean in over the floor from about 2 yalm up, so the cut takes them off above that. The floor's rim now shows; no shape of the game map is lost by it."})
json.dump(H,open("out/handoff.json","w"),indent=1)
