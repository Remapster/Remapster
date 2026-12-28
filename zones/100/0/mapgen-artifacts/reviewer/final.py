import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"J-11":"east cliff whole, field wall ends on it","J-12":"south cliff bends up to the east cliff in one line; the loose strokes are gone"})
d['coverage']['I-10']="long hill closed; two ruined walls as long as the drawn ones are missing, see finding; square ends are F003"
d['summary']="The south now closes as on the game map: one cliff line from G-11 to J-12, nothing drawn below it, and the way to La Theine Plateau open between its cliffs. All exits are open and all names are clear. Only blemishes are left: square ends on short walls, which are for compose, and two ruined walls left out though others of their size are drawn."
d['remarks']={
"cartographer:south-ground":"followed: one cliff line closes the zone from G-11 to J-12, close to the game map's; hills, field walls and arches south of it are gone, and the way to La Theine Plateau keeps both cliffs and its exit",
"cartographer:south-ground-1":"followed: no ground drawn in the box",
"cartographer:south-ground-2":"followed: no ground drawn in the box",
"cartographer:south-ground-3":"followed: no ground drawn in the box",
"cartographer:south-ground-4":"followed: no ground drawn in the box beyond the cliff line itself"}
d['changes']=[
{"id":"F003","status":"open","why":"Unchanged: wall-t51787 is square at both ends, wall-tf0c71, wall-tcf844, wall-te13a6 and wall-t98438 at one. wall-t79437 in F-10 is square at its west end too. It is for compose."},
{"id":"F008","status":"fixed","why":"Both strokes are gone with the whole southern row; one unbroken cliff line runs there."}]
d['new']=[{"role":"cartographer","cell":"I-10/a4","box":[1082,1303,1094,1323],"ids":["wall-t6740a","wall-tafe08"],"severity":"low","category":"missing","title":"two ruined field walls are left out, though others of their size are drawn",
"text":"The texture, the height map and the walkable floor show two more ruined walls that block the way: an L from about (1084,1305) down to (1084,1321) and east to (1092,1321), traced in part as wall-t6740a, and an L from about (1159,1281) east to (1175,1281) and up to (1175,1272), traced in part as wall-tafe08. Each is about 24 px long, as long as wall-te13a6 and wall-tb4c9e, which are drawn; the traces are shorter than the walls, which may be why they fell under the limit of 24 px in the handoff small-ruins. Right: draw both as built walls like their neighbours. tree.31 stands over the first one, so the decorator then moves that tree a little."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
