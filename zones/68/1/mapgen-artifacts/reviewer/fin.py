import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The three changes that the editors asked for are in the map: a ledge and a small red arrow at the foot of both steep ways, and the upper step of the bank. The upper caves are now lighter than the great cave, so the heights can be read. All ways, exits and names are right; one low blemish in the tone of the ramps is left for compose."
d['remarks']={
"cartographer:ramp-foot-ledges":"followed: ledge-2 at (1057, 1051) and ledge-3 at (1125, 1120) run from wall to wall on the step in the height map, with floor on both sides",
"cartographer:bank-upper-step":"followed: ledge-4 has the asked course, starts on the wall at (976, 1122) and ends open at (994, 1135), on the seam in the height map; ledge-1 is still there",
"decorator:ramp-foot-arrows":"followed: both arrows are there in the small size, south across ledge-2 and west across ledge-3, heads in the great cave and clear of pillar wall-5"}
d['new']=[{"role":"compose","cell":"H-8/d2","box":[1044,990,1066,1016],"ids":["tone.L0.b0","tone.L0.b1"],"severity":"low","category":"design",
"title":"The height tone of the ramps has blotches and hard edges",
"text":"At the top of the north ramp the change from light to dark is not one step across the way: near (1050, 1003) and (1050, 1011) there are round and notched patches, and strips along both walls change at another place, about y 1008, than the middle. The height map rises evenly there; only roots over the way stand out of it, at the same spots. H-02 asks for a ramp that goes from shade to shade along its length. Right would be clean steps straight across the way, without the roots. Also in: I-9 (the same patches near (1165, 1115) and (1173, 1116)), I-10 (the long south ramp climbs about 28 yalm, but has a single hard edge near (1128, 1258) and no shade between)."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"The north cave, the north-east chamber, the south-east cave and both exit ways are now clearly lighter than the great cave and the west tunnels, and alike among themselves. What is left, blotches and a hard edge on the ramps, is a new low finding."},
{"id":"F009","status":"accepted","why":"Looked again at (1175, 1052) and the other sills: the ledge still pales under the border of the arrow, but E-09 now says that a line it crosses fades there (Spalose, 2026-12-29). The ledge ends stay dark at the wall and the arrow shows the drop."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
