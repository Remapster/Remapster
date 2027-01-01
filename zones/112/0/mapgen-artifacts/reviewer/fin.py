import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("Both rings of ticket-2026-12-31 are pale in the finished map, in their old shape and place, and the walls, ways, pits and far cliffs hold up as in the last run. "
"One name is missing: the entrance to Dynamis - Xarcabard on the Beaucedine road, which the rule N-02 of 2026-12-30 asks for. One blemish for compose: past the Beaucedine exit the floor's edge does not follow the wall line.")
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['changes']=[]
d['coverage']['J-9']="the Beaucedine road is open with both sides; the entrance to Dynamis - Xarcabard at (1322, 1178) has no name, raised"
d['coverage']['K-9']="the road fades past z340 and the arrow leads on from its end; the floor's edge strays from the wall line near (1351, 1175), raised"
d['new']=[
{"role":"decorator","cell":"J-9/d3","box":[1296,1128,1518,1192],"ids":["marker.hand.dynamis_hieroglyphics.7"],"severity":"medium","category":"missing",
"title":"The entrance to Dynamis - Xarcabard has no name",
"text":"The brief's table of exits has Dynamis - Xarcabard (135) at (1322, 1178), and the zone's markers have dynamis_hieroglyphics at the same spot, on the floor of the Beaucedine road. The map shows nothing of it, and labels.json has no entry. N-02 (2026-12-30) gives a teleport to another zone that zone's name beside it, small and pale, and names the brief's table of exits for the places. Right: one label \"Dynamis - Xarcabard\", type door, without an exit arrow. labelspot finds room for it on one line on the paper north of the road, about x 1296 to 1516 and y 1130 to 1158, clear of walls, grid lines and the Beaucedine Glacier label. A short leader with its dot on the road's floor near (1318, 1178), clear of both walls, then crosses only wall-tf57b5. The place is set by hand and not exact; if you take the hieroglyphics for no teleport, say so in your reply and hand the question to the editor."},
{"role":"compose","cell":"K-9/a3","box":[1344,1160,1360,1188],"ids":["floor-12"],"severity":"low","category":"correctness",
"title":"The floor's edge strays from the wall line past the Beaucedine exit",
"text":"Past z340 the edge of floor-12 keeps its straight corners while the wall lines on both sides are shifted and rounded. On the south side a strip of bare paper up to about 3 px wide shows between the wall and the floor, from (1348, 1175) to (1354, 1185); on the north side a corner of the floor shows outside the wall, at (1346, 1162) to (1350, 1166), and a smaller one at (1357, 1168). F-01 and W-01 want the floor's edge exactly along the wall line, with no straight shape beside an uneven line. Right: floor-12 follows the two drawn sides, as floor-1 does west of x 1344."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
