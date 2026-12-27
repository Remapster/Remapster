import json
H=[
("five-wings",["cartographer","reviewer"],"The five wings are one building repeated: the east and west ones are turned by 90 degrees, the others are not. Draw one and repeat it. Most of the floor is at 0. The raised floor at 6 yalms is the ring room in the middle, the three small rooms on each of two sides of it, and the balcony over each of the two big halls. Ramps on the other two sides lead from 0 up to the ring room.",[216,118,296,170]),
("balcony-rim",["cartographer","reviewer"],"Each of the ten balconies (6 yalms) stands over the lower hall on a wall that bulges out. The hall floor runs in under the rim for about 1 map unit (4 px), and that strip is real floor. The trim halls shows the balcony, the trim under-balconies the strip and the foot of the wall below. Solid line at the rim; the foot of the wall lies hidden behind it. The box is one of the ten.",[252.6,124.6,259.4,129.5]),
("under-balconies-use",["cartographer"],"Use the trim under-balconies for the balcony strips only. It is cut at height 1, so the ring rooms, small upper rooms and upper ends of the ramps are gone in it, and the blue band round the ring is only the cut wall. In the preview of all trims a line both trims have is listed once: the outer lines of the ring rooms stand under this trim there, and they hold for halls too.",None),
("short-corridor-walls",["cartographer"],"The wall lines miss the sides of the short square corridors between the corner rooms and the halls, of the small middle rooms beside the ring, and most of the hexagon rooms at the wing tips. The walls are there in the picture: take them from the edge of the floor. No cut height or tracing setting tried brought them all.",[236,124,248,164]),
("door-slabs",["cartographer","reviewer"],"The short black bars across the corridors are the dark covers in the thickness of the wall at each doorway, wider than the opening. They are no walls across the way. Those on the outer sides of the corner rooms have no floor behind them: the wall is closed there.",[236,124,276,164]),
("shafts",["cartographer","reviewer"],"The middle of each ring room, and of the south room of the middle building, is an open shaft down through storeys of other maps. The black and white mesh and the round frame in it are far below or part of the device: no floor to draw. The game map draws the rim of the shaft as a clover shape; keep that. Bits of floor counted at -4 to -15 there are ledges in the shaft.",[251.5,139.5,260.5,148.5]),
("wing-tips",["cartographer","reviewer"],"The hexagon at the end of each wing holds a round device over an opening. The data has floor across the middle (about 2.4 yalms) with nothing drawn on it, so the picture shows a hole there. The game map draws the hexagon as plain floor: draw it whole.",[218,138.5,226.5,149.5]),
("north-corridor",["cartographer","reviewer"],"The corridor north of the long middle hall (u 254 to 258, v 200 to 216) is not on the game map, but it is walkable floor of this map in the data and is shown. Its north end is where the data ends, at v 200.",[254,200,258,216]),
("removed-shapes",["reviewer"],"The trims remove ceilings, vault ribs, lintels and the upper part of walls. Nothing the game map draws is gone.",None),
]
out=[]
for i,f,t,b in H:
    e={"id":i,"for":f,"text":t}
    if b: e["applies_to"]={"box":b}
    out.append(e)
json.dump(out,open("out/handoff.json","w"),indent=1)
