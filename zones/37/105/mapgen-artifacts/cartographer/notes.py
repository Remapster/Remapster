import json
W=[768,1156,960,1324]; E=[1088,1156,1280,1324]
H=[
dict(id="halls-no-exit",text="The map has no exit by foot: people arrive on the east platform and leave from the west one by teleporter. So one closed floor with no opening in the outer wall is right.",applies_to={"box":[704,724,1344,1270]},meant=True,**{"for":["decorator","reviewer"]}),
dict(id="south-panels-west",text="The floor south of the two square pillars is cut off on purpose: the pillars (SW and SE) are solid from the outer wall to the rim of the shaft. The panels are sloping feet of the walls. Drawn as floor with full lines, since they are part of the tower people stand in.",applies_to={"box":[800,1262,928,1322]},meant=True,**{"for":["decorator","reviewer"]}),
dict(id="south-panels-east",text="As south-panels-west, in the east tower.",applies_to={"box":[1120,1262,1248,1322]},meant=True,**{"for":["decorator","reviewer"]}),
dict(id="shaft-pit-west",text="The open shaft round the west platform is a pit (W-12): dark, and no walked floor seen at its bottom. The data has a square ground plane at -84 that no picture shows. Not found out: whether people can fall in, and what happens then.",applies_to={"box":W},**{"for":["reviewer","editor"]}),
dict(id="shaft-pit-east",text="As shaft-pit-west, in the east tower, with the plane at -100.",applies_to={"box":E},**{"for":["reviewer","editor"]}),
dict(id="ramp-between-rails",text="The two long lines in each tower are rails. The ramp between them has no surface in the pictures; the data has walked floor there, rising from -80 to -77.6, and on the whole disc. It is a ramp, no stairs. The edge of the lower floor under it (y 1174) is left out: about 1 to 3 yalm below, and a line there would look like a bar across the way.",applies_to={"box":[840,1116,888,1210]},**{"for":["decorator","reviewer"]}),
dict(id="pylons",text="Left out on purpose, as they are scenery: in each tower the three dark pylons round the platform (NW, NE, S) and the beams from the outer wall that hold them. They would help to know the place, as landmarks. The east tower is the same, 320 px east.",applies_to={"box":W},**{"for":["decorator"]}),
dict(id="gate-114",text="Door _114 fills the gate from the west hall to the west corridor and is shut in the 3D view. Its box is 46 px wide, but it reaches behind the frame: the doorway itself is 24 px, so the opening is 24 px (R-06). Drawn open, as a door that opens (E-01). The matching gate in the east at (1184, 1044) has no door.",applies_to={"box":[838,1036,890,1052]},**{"for":["decorator","reviewer","editor"]}),
dict(id="door-11u",text="Door _11u lies in the middle of the west platform, 1 by 1 yalm and with no height. It is no door in a wall, most likely what sets off the teleporter, so there is no line at it.",applies_to={"box":[856,1228,872,1244]},**{"for":["reviewer"]}),
dict(id="shut-gates",text="The gates at the north ends (864, 728) and (1184, 728) and at the outer ends (708, 884) and (1340, 884) hold a shut door model, with no door and no exit in the data: a wall line (E-01).",**{"for":["decorator","reviewer"]}),
dict(id="raised-way",text="The way between the halls rises from -80 to -74 at the middle gate. Its sides are ledges up to 6 yalm high. They end where the drop falls to about 1 yalm; the ramp in the same hall leads back up, so no red arrow (E-09).",applies_to={"box":[892,832,1156,936]},**{"for":["decorator","reviewer"]}),
dict(id="hand-markers",text="The markers map_to_e (1139, 1273) and teleporter_f (915, 1278) lie on the floor south of the pillars, which nobody walks to, and close to a wall line (2 to 3 px). They were set by hand. Should they stand on or beside the platforms instead?",**{"for":["decorator","reviewer","editor"]}),
]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Temenos, map 37/105: cartographer, round r0

First drawing. No feedback, no findings and no game map, so shapes and places come from the texture map, the height map, the floor data and the 3D view.

## Drawn
- Two halls with four side rooms, the raised way between the halls, the two corridors south and the two towers. The map is even from left to right, so the east half is the mirror of the west half.
- All ground is laid stone: built walls and built floor.
- The side rooms are floor with walls (R-02): they have no door in the data.
- Open gates are 24 px wide, the true width of the doorways.
- Each tower: outer wall, open shaft as a pit, the ramp with its two rails, and the round platform on level 1.

## Left out or moved on purpose
- The traced boxes across the side gates and the middle gate: dark panels over the frames, no walls.
- The gate frames, which stand out about 1.5 yalm, and the small steps in the side rooms' walls (W-07).
- The three narrow gaps in each tower's outer wall (NW, NE, S), under 2 yalm wide. The square pillars SW and SE are as narrow, but they block the way round, so they are drawn.
- The traced line across the ramp, the feet of the pylons, the pylons and their beams.
- The traced lines of the east corridor lie at -88, under the floor. The walls stand where the floor ends (x 1147 and 1221), as in the west.

## Unsure
- Whether people can fall into the shafts. The data has a plane there (-84 west, -100 east) that no picture shows. Drawn as a pit.
- Whether anybody gets onto the sloping panels round the shafts. North of the pillars they join the corridor; south of them they are cut off. All are drawn as floor, with full lines.
- Door _114: its box is 46 px wide, the doorway 24 px. `svgq doors` calls it narrow for that reason.
- The two markers set by hand stand on the cut-off floor, not on the platforms.

## Checks
- `svgq finish`: no loose ends, no drop without a line. `doors` names _114 (narrow) and _11u (no line); both are explained in the handoff.
""")
