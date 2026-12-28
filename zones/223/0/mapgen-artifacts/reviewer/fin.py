import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The ship reads at once: deck, foredeck steps, way down, stern stairs and raised cabin are all there, and every way people walk is open. Two blemishes are left: the stern deck's edge lies a little too far out, and the floor of the way down has a stepped patch."
d["remarks"]={"decorator:no-sea":"followed: no water, waves or shore, plain paper all round the ship"}
d["new"]=[
{"role":"cartographer","cell":"G-13/a3","box":[789,1406,1259,1775],"ids":["wall-tb59fd","floor-1"],"severity":"low","category":"correctness",
"title":"The stern deck's edge lies on top of the ship's side",
"text":"From about y 1406 to the stern, wall-tb59fd and the edge of floor-1 run along the outer side of the pale rail, not along its inner foot, so a strip of the hull's top (6 to 8 yalms) is drawn as deck (3.2 yalms). The height map has the foot at x 818 at y 1500 (drawn about 804), at x 836 at y 1600 (drawn about 819) and at y 1684 at x 877 (drawn about 1707). At the stern itself the data's floor goes on under the wooden ledge to about y 1763 (drawn 1775). Farther north the edge is within about 5 px, for instance at y 843 and 1253. Right: the edge follows the inner foot all the way round, as the handoff bulwark-tops says, the same on the east side. The decorator's rail, which now stops at rib 6 because the edge moves out over it, can then go on to the stern. Also in: F-11, F-12, F-13, G-14, H-14, I-13, I-14, J-11, J-12, J-13."},
{"role":"compose","cell":"H-8/b1","box":[965,940,1083,1024],"ids":["floor-2"],"severity":"low","category":"design",
"title":"Stepped patch in the floor of the way down",
"text":"The floor of the stairs to the Lower Deck (floor-2, on context) fades to the paper colour only in its middle, from about y 945 to 1012. Along both sides and the south end a rim about 12 px wide keeps the light deck colour, with a small stair-stepped edge at full size, so it looks like a separate shape lying on the steps. Right: the floor fades evenly from side to side right up to its walls, or keeps one tone. Also in: H-7."}]
json.dump(d,open(p,'w'),indent=1)
