import json,re
f=lambda p:dict(re.findall(r'id="(pond[^"]*)"[^>]*? d="([^"]*)"',open(p).read()))
o,m=f('original.svg'),f('map.svg')
ids=[k for k in o if k not in m]
assert len(ids)==58
P=" The basins stand empty: the ponds are missing (new finding)."
cov={
"S1":"Tower H-4: wall-307 shuts the landing at the tower's foot, nothing behind it. Clean.",
"S2":"Place 1: the original draws no rubble there and the stairs are whole, so no change is right. Alcoves G-5 and F-6 are shut by wall-691 and wall-667, the way at G-6 by wall-206; the spoke behind is pale as in the original."+P,
"S3":"No way changed here; walls and plinths as in the original."+P,
"S4":"Alcoves I-5 and J-6 are shut by wall-595 and wall-619, the way at I-6 by wall-139."+P,
"S5":"Tower E-7: wall-319 shuts the landing at the tower's foot, nothing behind it."+P,
"S6":"Alcove E-8 is shut by wall-766."+P,
"S7":"Shrine door shut by wall-344; the ways by the forecourt stairs shut by wall-364 and wall-350. pond-room-526-2 and -4 are drawn, but the two longer basins north of them, at (993,1138) and (1055,1140), stand empty (new finding).",
"S8":"Tower K-7: wall-310 shuts the landing at the tower's foot, nothing behind it."+P,
"S9":"Alcove K-8 is shut by wall-523."+P,
"S10":"Alcove F-9 is shut by wall-742, the way at F-8 by wall-286; the spoke behind is pale as in the original."+P,
"S11":"Tower F-11: wall-316 shuts the landing at the tower's foot, nothing behind it."+P,
"S12":"Tower J-11: wall-313 shuts the landing at the tower's foot, nothing behind it."+P,
"S13":"Alcove J-9 is shut by wall-547, the way at J-8 by wall-68."+P,
"S14":"The two covered ways of the south terraces are shut by wall-421 and wall-397, which now run through without a gap, and no sides are left behind."+P,
"S15":"Hall of the Gods: wall-322 shuts the landing at its door, no way, arrow or name behind it. Clean.",
"whole":"Same islands, ring, spokes, towers and hall as the original and the game map. No exit signs or list are left. Misareaux Coast stands under the south landing, 36 px from the confluence it names, clear of lines. The one difference without a reason is the water: 58 of the original's 60 ponds are missing."}
new=[{"role":"decorator","cell":"H-9/b2","box":[652,627,1396,1346],"ids":ids,"severity":"medium","category":"missing",
"title":"58 of the 60 ponds of the original are missing",
"text":"The original (130/0) fills the basins beside the courts, terraces and forecourts with green water, 60 shapes of class rm-f-pond. Here only pond-room-526-2 and pond-room-526-4 are drawn; the other 58, named in ids, are gone, and their basins show the bare colour of the land, so they read as sky or solid blocks. This zone has the same water: the brief's table 'Hollows with water' lists deep water in these basins, for example at (993,1138), (1055,1140), (949,670), (1355,967), (771,1206) and (906,1318), and W-12 says each such hollow is a pond. The table of what differs in the game lists only gone exits there, not gone water, so nothing explains the loss. The walls round the basins are the same as in the original. Right looks like this: the 58 shapes back in decor.svg on the layer water, class rm-f-pond, with the ids and shapes of original.svg (its coordinates are a quarter of the px of the map: pond-room-526-2 is there at 262,291 and here at 1048,1164). Keep the two ponds that are drawn. Also in: E-7, E-8, F-6, F-9, F-10, G-5, G-10, G-11, H-5, I-5, I-10, I-11, J-6, J-9, J-10, K-7, K-8."}]
json.dump({"format":"remapster-review-delta/1","summary":"All 23 ways of the original whose exits are gone here end at a wall, with no floor, arrow or name left behind them, and the walls and landmarks agree with the original and the game map. The one fault is the water: the original now has 60 ponds in the basins of the islands, this zone's data has the same water, and only two of them are drawn here.","remarks":{},"coverage":cov,"new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
