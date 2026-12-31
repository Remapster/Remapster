import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The seven changed remarks are all followed: the two ruined walls are closed, the Spire is a tower on plain floor with full lines and no arrow, the rock symbols are gone and all 41 grid pieces stand where they were asked. The five grounds, pits and doors are right. One thing is missing: the way out to Pso'Xja on the southern ground has no name."
f='followed'
d['remarks']={k:f for k in ["cartographer:close-ruin-wall-gap","cartographer:close-shut-ruin-door","cartographer:spire-ground-plain-floor","decorator:no-rock-symbols","decorator:spire-tower-from-front","decorator:spire-no-exit-arrow","decorator:grid-signs-at-edges"]}
d['new']=[
{"role":"decorator","cell":"H-9/b3","box":[998,1126,1050,1178],"ids":[],"severity":"medium","category":"missing",
 "title":"the way out to Pso'Xja has no name",
 "text":"The brief's table of exits has a way to Pso'Xja (9) at px (1023, 1152), in the west lobe of the southern ground; features.geojson has it as marker.hand.promyvion_exit.15 with zone 9. It is no zone line, so labels.json got no entry for it, and nothing on the map says that one can leave here. N-02 asks for the zone's name, small and pale, beside a teleport to another zone, and names the brief's table as the source. Right would be one label \"Pso'Xja\" of the type door beside that spot, with no arrow; the bare paper left of the lobe has room, near enough to need no leader (N-10: about 40 px). The place is set by hand and not exact, so the name need only point at the lobe. The other four promyvion_exit markers have no zone in the data and get no name."},
{"role":"cartographer","cell":"K-9/d2","box":[1436,1118,1452,1134],"ids":["wall-28"],"severity":"low","category":"design",
 "title":"the rock wall-28 looks like a square box",
 "text":"wall-28 is drawn as a square with nearly straight sides, about 14 px wide, and reads as a pillar or a small room beside the uneven rocks round it. The texture (full trim) shows a rounded rock of about eight sides there, px 1439 to 1450 by 1120 to 1132. The square is that of the walkable floor and of the unseen wall round the rock, so size and place are right. W-01 has rock natural and uneven: cut the four corners of the outline so that it follows the rock, and keep its size."}]
d['changes']=[
{"id":"F001","status":"accepted","why":"The six stencils rock-13 to rock-18 are gone, seen in H-7, L-10 and M-10, and the conifers stay. What is left is that six larger rocks have a light fill and the ten small ones, wall-23 to wall-32, bare paper. The fills stay by the remark no-rock-symbols, and the bare paper is W-08, so neither role can settle it; the report puts it to the editors."},
{"id":"F002","status":"fixed","why":"All the free ends named there now taper to about half their width, as W-10 has it for a short built wall: wall-3, wall-5, wall-6, wall-7, wall-8, wall-9 and wall-10, seen in D-6, E-6, D-7, E-7 and F-7. The sides of the open doorway at (598, 829) keep their full width."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
