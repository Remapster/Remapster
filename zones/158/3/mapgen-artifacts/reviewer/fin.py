import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The drawn floor, walls, stairs and landmarks are right and read like the game map. Neither of the two new rules of the ticket is met yet: the wells of both stairs are filled as holes, not as pits, and the teleport to Stellar Fulcrum has no name."
d['new']=[
{"role":"cartographer","cell":"I-6/d4","box":[1197,813,1235,1235],"ids":["wall-2","wall-3"],"severity":"medium","category":"wrong",
"title":"The wells of both stairs are filled as holes, not as pits",
"text":"wall-2 (centre 1216,832) and wall-3 (centre 1216,1216) have data-hole=\"1\", so compose fills them grey-brown as a hole people can drop through. The 3D view of the whole zone shows a raised rim round each well, and the cartographer's handoff stair-wells gives it as about 1.5 yalm, more than people walk up. By W-12 a shaft over floor of a lower map is a pit where a rim keeps people out; its example is the same tower, 158/2. Right: data-pit=\"1\" in place of data-hole on these two shapes, their outlines as they are, so that both are brown. The handoff stair-wells should then say pit. Also in: J-6, I-7, J-7, I-9, J-9, I-10, J-10."},
{"role":"decorator","cell":"F-10/d1","box":[795,1210,838,1253],"ids":["warp-platform"],"severity":"medium","category":"missing",
"title":"The teleport to Stellar Fulcrum has no name",
"text":"The brief's table of exits has a way to Stellar Fulcrum (179) in F-10, set by hand at 772,1273, just outside the wall of the south-west chamber. The only thing there that can be it is the raised warp platform (centre 811,1237), where the texture shows a bright star. labels.json has no name for it, so a player cannot tell that the platform leads out of the zone. By N-02 a teleport to another zone has that zone's name beside it, small and pale. Right: a label \"Stellar Fulcrum\" of type door, its anchor on the platform, with no exit arrow. svgq.py labelspot finds room just under the chamber, box 731,1277 to 891,1305, clear of the walls and grid lines and about 24 px from the platform, near enough to need no leader (N-10). The platform keeps its shape."}]
json.dump(d,open(p,'w'),indent=1)
