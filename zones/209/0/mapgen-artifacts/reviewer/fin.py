import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The cave reads at once: two exits, one junction, one closed chamber, and every wall joins and follows the floor. Nothing stops a player. What is left is a hard edge of tone in the west tunnel and a protocrystal marker that lies in solid rock."
d["new"]=[
{"role":"compose","cell":"D-6/d2","box":[558,704,572,816],"ids":["floor-1"],"severity":"low","category":"design",
 "title":"A hard edge of tone crosses the west tunnel",
 "text":"From (561, 706) to (567, 811) the floor changes from one shade to the next along one straight, sharp line, from wall to wall. The other change of shade in the same tunnel, at y 1000 to 1030 in E-8, is soft. The height map has a smooth climb at both places, with no step, so the line can be taken for a kerb or a seam. Right is a soft change like the one in E-8. The two shades themselves are fine."},
{"role":"data","cell":"I-6/d4","box":[1170,806,1190,826],"ids":[],"severity":"medium","category":"correctness",
 "title":"The protocrystal marker lies in solid rock",
 "text":"The brief puts the marker at (1180, 816). There is no floor there, neither in walkable.geojson nor in the texture or height map; the nearest floor is the chamber, about 130 px to the east. On the finished map the icon would stand on bare paper outside the cave. It probably belongs in the chamber: the passage to map 209/101 is set by hand at (1447, 710), beside a tiny hole in the floor data. That is a guess, as the 3D views show no crystal, so the place needs a look in the game. The drawing needs no change for it."}]
json.dump(d,open(p,'w'),indent=1)
