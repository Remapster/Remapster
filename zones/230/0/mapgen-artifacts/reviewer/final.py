import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The five new remarks are followed: the tavern front is closed, the Tanners' walkway has its steps and gold strip, and the arcades and the openings on Victory Square are kept. All exits are open and all names are there. One place misleads: beside the gate to Northern San d'Oria two wings behind the gate's walls are drawn open to the way. The rest is small and for compose."
d['coverage'].update({
"I-7":"the way to Northern San d'Oria is open and fades out north, but the two wings beside the gate lie open to it with no wall between: raised for the cartographer",
"H-7":"Watchdog Alley's name stands clear of walls and rooms; only the outer tip of the gate's west wing shows here",
"J-7":"the armour shop's leader is clean; the outer tip of the gate's east wing belongs to the finding at I-7",
"K-6":"the tavern front is one line without openings, as tavern-front-closed wants; _6ek, _6el and _6en are shut on purpose; the balcony keeps its ledge but has no shadow at its foot, raised for compose"})
d['new']=[
{"role":"cartographer","cell":"I-7/b4","box":[1076,926,1229,962],"ids":["wall-t6880b","wall-tceb40","ledge-1","ledge-2","floor-27"],"severity":"medium","category":"missing",
"title":"The gate's walls beside the way to Northern San d'Oria are missing, so two closed wings look open",
"text":"Between y 934 and 960 the middle way is open on both sides, at x 1126 and x 1178, into a wing on the west (x 1076-1126) and one on the east (x 1178-1229). A player would think they can walk in there. They cannot: the walkable floor ends at the gate's walls, the 3D view from (1152,935) to the east and to the west shows a stone base higher than the eye (1.5 yalm above the floor) with the gate's tower on it, and the game map draws a line there on both sides. Right: one built wall on each side along the edge of the walkable floor. In the west about from (1139,928) down to (1139,935), slanting to (1126,947) and down to the corner of ledge-1 at (1126,960); in the east mirrored, from (1165,928) by (1165,935) and (1178,947) to the corner of ledge-2 at (1178,960). These corners are those of the height map. The outer outline of both wings and their floor can stay, as the game map draws them; the way in the middle stays open. This does not touch the openings of remark keep-victory-openings, which lie at y 990 to 1026. Also in: H-7, J-7."},
{"role":"compose","cell":"K-6/d2","box":[1424,705,1490,772],"ids":["ledge-t66308"],"severity":"low","category":"missing",
"title":"The tavern's balcony has no shadow at its foot",
"text":"The balcony lies at 5.8 to 6.8 and the street below it at -1.0, but the street along ledge-t66308 has the plain floor colour right up to the line (#f1daa4 from 3 px to 24 px away). The other raised walkways, such as those in K-7 and M-7, have their shadow. H-06 wants one along the foot of every drop. Also in: L-6."}]
d['changes']=[
{"id":"F037","status":"open","why":"partly done: ledge-t74739 now ends in a point at 551,871, and the ledge ends at the openings of Victory Square (y 990 and 1026) are right as they are, since W-10 keeps ends at an opening wide. Still square is the same kind of end on the east side: ledge-t2cfc3 at 1600,845 in M-7/a1, where the ledge only runs beside the walkway's stairs"},
{"id":"F040","status":"open","why":"the hook is still there, very faint: two pale dashes turn the corner at about 744,1271 to 1280, and the same past the exit to East Ronfaure at about 1560,1271 to 1281"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),len(d['remarks']))
