import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The halls, octagons and corridors stand where the data has them, the walls join, and all five ways to the other maps are open. One corridor, south of the east hall, ends open at a door with nothing behind it and reads as a way on. The rest is clean but for ragged shade changes on the ramps."
d['new']=[
{"role":"cartographer","cell":"J-9/b3","box":[1264,1150,1288,1180],"ids":["wall-te0efd","wall-tc2dbe","floor-9"],"severity":"medium","category":"wrong",
"title":"The east hall's south corridor ends open where nothing goes on",
"text":"wall-te0efd and wall-tc2dbe stop at 1267,1173 and 1285,1173, and floor-9 is cut off square between them. It reads as a way on, or as an unfinished line: the five real passages fade out, this end does not. The brief lists no exit or passage here, and in the 3D view of the whole zone a solid door slab (_pmh) fills the corridor's end from wall to wall, with no floor behind it. The game map closes the end with a line. Right: one straight wall across the end, from 1267,1173 to 1285,1173, joined to both side walls, with nothing drawn past it. The brief's general line that each door needs an opening does not help here, as this door leads to no floor on any map of the zone."},
{"role":"compose","cell":"K-8/b1","box":[1398,983,1410,1002],"ids":["floor-9"],"severity":"low","category":"design",
"title":"Shade changes on the ramps end in ragged points",
"text":"Where a ramp goes from one shade to the next, the edge between the two is a lobed point, like a torn arrowhead, about 7 to 12 px long. On floor with straight built walls it looks like a stain. H-02 shows the shades meeting in a straight line across the way. Clearest here at 1403,992; also in I-8 at 1147,992, J-9 at 1276,1120, F-9 at 828,1120 (floor-2) and, faintly, F-7 at 764,866 (floor-2)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
