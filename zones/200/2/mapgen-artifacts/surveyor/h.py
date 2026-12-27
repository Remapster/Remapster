import json
C=["cartographer","reviewer"]
def h(i,t,b,f=C): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
H=[
h("floor-holes-north","White gap in the corridor: a real hole broken through the paving, not a fault of the trim. A cave of map 200/1 lies under it. People walk past it; the walls of the corridor run on beside it. The wall lines jump at the hole and need mending.",[213,197,219,203]),
h("floor-holes-middle","Two real holes in the paving of the middle corridor, around (231.5, 244) and (232, 251). A cave lies about 4 yalm below. Its rock rim (mesh 0:164) is removed: it showed as a brown seam between the four middle chambers, which have solid walls there.",[229,241,235,255]),
h("floor-holes-southwest","Real holes in the paving: three around (204, 280), one at (199.5, 284.5). A cave of map 200/1 lies under them.",[197,277,209,287]),
h("rubble-removed","Every small loose object of the map (rubble, fallen beams, crates, shelves, lights; meshes x_01 to x_16) is removed in the trim. The paving under it is whole. walkable.geojson still has specks outside the walls where rubble sticks into the rock: draw no floor there.",[188,144,301,320]),
h("way-not-on-game-map","The game map does not draw the ways north of the north gate hall: the corridor from the gate (248, 192) by (248, 184) to the east, the exit corridor up to (296, 144) and the corridor at u 280 down to (280, 216). They are real floor of this map, joined to what it draws, and the exit to Sauromugue Champaign lies there. The trim shows them. The floor climbs to about 19 yalm.",[236,143,301,218]),
h("gates","The gate halls end at a double door: _5ki in the north at (248, 192.5), _5k9 in the south at (248, 303.5). The ledges and beams over both, at 6 yalm and more, are cut away and marked as no floor. In the trim the south hall ends at the gate because the way beyond belongs to map 200/3.",[244,191,252,305]),
h("cave-loops","Rock stands between two branches of the tunnel at (269, 279.5), and a rock spur between the bends at (263.5, 216.5) and (279.5, 281). These small gaps are rock, not holes.",[250,208,286,288]),
h("closed-ends","These corridor ends are dead ends or carry a straight end in the data that is no passage in the brief: (237, 184), (296, 205), (232, 221), (232, 275), (200, 269), (189, 280), (211, 280), (208, 200). Seen in 3D with the whole zone, the ends at (189, 280) and (208, 200) are closed by a wall. The others were not looked at one by one.",[188,183,298,282]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Survey of map 200/2, Garlaige Citadel, r0

One trim, `citadel`. No floor of this map lies over other floor, so one is enough.

## What is removed, and why

- Everything more than 3 yalm over the floor: ceilings and vaults.
- Rubble, fallen beams, crates, shelves and lights (meshes x_01 to x_16). They lie on the paving, or stick through the walls into the rock and gave stray specks.
- The rock rim of a cave 4 yalm under the four middle chambers (mesh 0:164). It looked like floor joining them.

Marked as no floor: ledges over the two gates (4.1 m.u.² each) and the parts of two rubble heaps inside solid rock (2.1 m.u.² each).

## Result

The cover passes: 98.4% of the target, 98.3% of all floor, no patch missing. What stays hidden is thin edges along walls and the low door openings of the chambers. The rubble was dropped although it lowers the share a little (it was 98.7%): the specks outside the walls still count as floor. The wall lines went from 111 to 95.

## Remarks and findings

None this round.

## Unsure

- The white gaps in three corridors are real holes over caves. Whether to draw them is for the cartographer and the reviewer; the game map does not show them.
- The game map leaves out the ways north of the north gate, with the exit to Sauromugue Champaign. They are shown.
- The margin over the 98% limit is small (98.3%).
- Not every dead end was looked at in 3D (`closed-ends` in the handoff).
""")
