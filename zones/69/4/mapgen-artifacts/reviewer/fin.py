import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is true to the data and the game map: every way is open, all eight passages run on and fade, and both ledges and their one-way arrows stand on real drops. One blemish is left: the south dead end is drawn as a sharp point."
d['new']=[{"role":"cartographer","cell":"G-12/b3","box":[854,1556,876,1574],"ids":["wall-tdb1c2","floor-1"],"severity":"low","category":"correctness","title":"The south dead end is a sharp point, the tunnel ends blunt",
"text":"wall-tdb1c2 runs (871,1561), (865,1571), (858,1561), so the dead end looks like a spear tip. In the texture and the walkable floor the tunnel keeps nearly its width down to about y 1567 and ends blunt, and the game map draws a blunt end too. Right would be an end about 10 px wide, for instance (870,1562), (869,1567), (865,1570), (859,1569), (858,1562), with the edge of floor-1 on the same points."}]
json.dump(d,open(p,'w'),indent=1)
