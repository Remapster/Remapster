import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map has what the ticket and the remarks ask for: the big trees, the crystals, the brown pits, the covered dead ends and the arrow at the northern exit to The Boyahda Tree. Two faults are left for the decorator: a bough of tree-2 closes the only way south from Ro'Maeve, and Dragon's Aery has a brown exit arrow although people only arrive there."
d['remarks']={
"cartographer:close-dead-ends":"followed",
"cartographer:crystal-pits-filled":"followed",
"decorator:boyahda-north-arrow":"followed",
"decorator:trunk-2-shorter":"followed",
"decorator:crystals-in-the-ways":"followed: all 16 stand with floor beside them; crystal-1, crystal-11 and crystal-12 are smaller than 14 px, as their ways are narrow",
"decorator:giant-trees":"followed for all 20 trees, except that tree-2 hides its way across the whole width: a new finding. Trees 15 to 17 stand before the narrow way behind them, which still shows on both sides of each"}
d['new']=[
{"role":"decorator","cell":"F-6/a3","box":[722,776,758,798],"ids":["tree-2"],"severity":"medium","category":"readability",
"title":"A bough of tree-2 closes the only way south from Ro'Maeve",
"text":"The lowest western bough of tree-2 reaches to (726, 791) and touches the west wall wall-t0650a there; the trunk covers the east wall. So the way is crossed from wall to wall, and at zoom 1 and 2 the northern arm seems to end at the tree. It is the only way from Ro'Maeve to the rest of the map. The walkable floor is open there, about 20 px wide. The remark giant-trees asks that no tree hides a way across its whole width, and lets the foot move up to 20 px. Move tree-2 about 12 px east, its foot from about (750, 820) to (762, 820), on the land behind the wall, so that about 10 px of clear floor show between the bough and the west wall. Keep its size."},
{"role":"decorator","cell":"I-10/a1","box":[1070,1215,1182,1245],"ids":["exit.zone_line:z3d6"],"severity":"medium","category":"wrong",
"title":"Dragon's Aery has a brown exit arrow, but people only arrive there",
"text":"The brief marks the exit z3d6 as one where people only arrive. E-09 says that no brown exit arrow stands at such an exit, and that its mouth gets the red arrow in the direction people can go. The map has a brown arrow pointing west out of the zone, so a player reads that they can leave here. Take that arrow off the label and keep the name. Set a second rm-one-way at the mouth, at about (1134, 1233), pointing east, at about 0.3 of its size so that floor stays free above and below it. one-way-1 on the bank at (1182, 1225) stays as it is: it marks the drop. If the label format cannot leave the arrow out, say so in your reply, and the finding goes to compose."}]
d['changes']=[
{"id":"F012","status":"fixed","why":"The northern exit has its own arrow now, from (1294, 1448) to (1294, 1392). It starts where the way fades out, points north and is clear of tree-18 and the wall."},
{"id":"F013","status":"fixed","why":"The top of trunk-2 ends at y 975 on the land side of wall-t9bc7b, and the narrow way beside it is free over its full width."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
