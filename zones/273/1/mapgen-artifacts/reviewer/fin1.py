import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["K-13"]="pale side of the tunnel behind the palisade, clean"
d["coverage"]["K-14"]="that tunnel is closed at its end, where mg view shows solid rock"
d["summary"]="The end chamber has its two-way arrow and the palisade in the south-east shuts its way, both as they should be. New is an opening in the west chamber that nobody asked for: it draws a second way out to Outer Ra'Kaznar beside the one the arrow marks, while the editors have left that exit open."
d["new"]=[{"role":"cartographer","cell":"D-8/a3","box":[428,1012,480,1060],"ids":["floor-21","wall-97","wall-tc6250","floor-1"],"severity":"medium","category":"wrong",
"title":"The new opening of the west chamber gives one exit two places",
"text":"The chamber's wall is now open from (457,1019) to (470,1036), with a covered way (floor-21) to the south-west. The arrow to Outer Ra'Kaznar still starts at (421,993), at a closed piece of the wall further north, and points west. So the map shows a way out without an arrow and an arrow without a way out, and E-05 (the arrow starts where the drawn road ends) cannot be met: the remark outer-rakaznar-exit-open-question calls this exit not settled, asks for nothing and forbids moving the exit or its label. The gateway of built stone is there in mg view and is probably the way out, but in the game the walks were stopped in that corner, its panel did nothing, and stops.geojson has an unseen wall at (465,1027) to (467,1030). The game map draws the chamber closed. Right, until an editor has settled it: close the chamber again on its old course, from (457,1019) by the south-west corner to (470,1036), as the last review saw it, and take out floor-21. Keep the handoff outer-rakaznar-gate, addressed to the editor, so that opening, name and arrow can move there together."}]
d["changes"]=[
{"id":"F004","status":"open","why":"Unchanged: the faint hook at Yorcia Weald from (1398,1151) and the shorter ones at Cirdas Caverns and Marjami Ravine are still there."},
{"id":"F007","status":"fixed","why":"The two-way arrow lies across ledge-8 with one head on each level, clear of the walls; the ledge keeps its line and fades only under the glow. The small shift from the vine is fine."},
{"id":"F008","status":"fixed","why":"wall-95 shuts the way at the palisade from wall to wall, and the tunnel behind has pale sides. Its closed end is right too: mg view from (1343,1740) shows solid rock there."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index("## Routes")
r="""# Review r1, map 273/1 Woh Gates

All 36 cells of this review looked at. F007 (two-way arrow at the end chamber) and F008 (palisade in the south-east) are fixed. F004 (hooks at the exit ends) stays open, low, for compose. The ticket's points are on the map, now also the two-way arrow with its longer tail.

New is one medium finding for the cartographer: the west chamber was opened at the built gateway, while name and arrow of Outer Ra'Kaznar stay where the editors' remark keeps them. Until an editor settles the exit, the chamber should be closed again.

"""+r[i:]
def rep(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
rep("The chamber is closed and the arrow starts behind its wall, see below.","The chamber now has an opening in the south-west and the arrow starts elsewhere; raised.")
rep("ends at a line with nothing to explain it; raised (two-way arrow).","the two-way arrow now shows the climb.")
rep("The way to J-13 looks open but a palisade shuts it; raised.","The way to J-13 now ends at the palisade's line, with a pale closed tunnel behind.")
a=r.index("- **Outer Ra'Kaznar (D-8).**"); b=r.index("- **The vine in G-11.**")
r=r[:a]+"""- **Outer Ra'Kaznar (D-8), for an editor to settle.** Either the gateway at about (463,1028) is the way out: then the opening stays and name and arrow move there. Or it is not known: then the chamber is closed, as the game map has it, and the arrow stays at the listed place in the rock. The 3D view speaks for the gateway; the try in the game and an unseen wall in the data speak against taking it as settled. I asked for the second, as the remark says not to move the exit.
"""+r[b:]
rep("The game map draws the way open. Nothing","The game map draws the way open, also at its far end, where the 3D view shows rock. Nothing")
open('out/report.md','w').write(r)
