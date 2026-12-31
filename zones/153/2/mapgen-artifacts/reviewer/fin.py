import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"I-12":"The southeast tunnel's walls are natural and closed; the red faces in the data run along the foot of the walls, a low shelf that needs no line (W-05).",
"J-12":"The exit is open; the short way on bends south and fades out. Clean.",
"J-13":"The exit's arrow starts where the way fades out, and its head points at Cloister of Storms; nothing touches the name."})
d['summary']="The map is complete and easy to read, and the three red arrows that falls-one-way asks for stand in the right places. The falls under them have no ledge line yet, so the arrows cross plain floor. The rest is clean."
d['remarks']={"decorator:falls-one-way":"followed"}
d['new']=[{"role":"cartographer","cell":"H-6/b1","box":[1008,728,1034,750],"ids":["floor-7","floor-8","floor-9"],"severity":"medium","category":"missing",
"title":"The three falls have a red arrow but no ledge line",
"text":"In the north, west and east ways the red arrows cross plain floor: nothing shows the drop they stand for. The ground falls from about 16.6 to 5 yalms there. In the north the walkable floor breaks off from y 742 (14.6 yalms) to y 728 (9.0), about 50 degrees steep; stops.geojson has a drop at the same place in all three ways. falls-one-way says that they are one-way, so W-05 (a tunnel that crosses a drop) asks for the ledge line across the way, under the red arrow. Right is one natural line (rm-s-wall) at the top of each steep part, from wall to wall, ending on both walls: north at about y 742, from wall-tb2071 at x 1009 to wall-tdcec0 at x 1033; west at about x 742, from wall-t4482a at y 1015 to wall-t6726c at y 1039; east at about x 1305, from wall-tdcec0 at y 1015 to wall-t00714 at y 1041. The floor goes on under the line on both sides, and the ways stay open at their ends. The arrows one-way.north, one-way.west and one-way.east stay as they are: their tails start about 4 px before these lines. The passages at F-6 and G-10 are level and get no line. Also in: F-8, J-8."}]
d['changes']=[{"id":"F001","status":"fixed","why":"The question is answered: falls-one-way says that the three ways are one-way, and each has its red arrow now. The ledge line that is still missing is a new finding for the cartographer, at H-6, F-8 and J-8."}]
json.dump(d,open(p,'w'),indent=1)
