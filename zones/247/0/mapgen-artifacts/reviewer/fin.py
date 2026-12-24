import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is clear and close to the game map: the cliff is closed all round, both basins and the covered way out are open, and the five gold tents, the spring and both names are there. The fences, windmills and tunnel agree with the data. Two small blemishes are left, both low."
d["new"]=[
{"role":"compose","cell":"I-7/d1","box":[1182,832,1244,850],"ids":["wall-t749e4","wall-t8cf69"],"severity":"low","category":"design",
"title":"Free ends of the two east fences are cut off square",
"text":"wall-t749e4 ends at (1195,836) and wall-t8cf69 at (1238,846), both in open floor, and both are drawn at full width with a square end. W-10 wants a wall line that ends in the open to taper to a point. The ends are in the right place, so the drawing needs no change. The west pair, wall-td1e13 and wall-1, may keep full width: they stand on both sides of the gate. Also in: J-7."},
{"role":"cartographer","cell":"F-12/d1","box":[803,1490,851,1560],"ids":["floor-3"],"severity":"low","category":"design",
"title":"Ground changes tone in a straight line across the covered way at the zone line",
"text":"floor-2, the covered way, has the colour of the land (rm-f-paper). floor-3, the way past the exit, goes on under the same rock but is rm-f-floor_field, so a slightly darker patch starts at a straight edge at y 1498. E-08 gives a covered way the colour of the land. Right would be rm-f-paper for floor-3 too, with its shape, layer and data-covered as they are, so that only the dashed sides go on and fade. Also in: G-12."}]
json.dump(d,open(p,'w'),indent=1)
