import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is sound and ready but for one thing no role can change: the floor has a single tone though it climbs 50 yalm, which is now a finding for compose. The exit arrow points at its name, and the four thick columns in the big hall are drawn as small closed walls."
d['new']=[{"role":"compose","cell":"E-10/d3","box":[644,1273,713,1373],"ids":["floor-1"],"severity":"medium","category":"design",
"title":"Connected floor gets one tone, though it climbs from -34 to 16 yalm",
"text":"Takes the place of F001. The hall at -34 yalm, the tunnel by the passage to 68/3 at -5 and the exit tunnel at 16 all have the colour #eac883 in map.svg, at (1340, 810), (995, 1110) and (672, 1310), and there is one tone shape, tone.L0.b0. H-01 wants higher floor lighter, and H-02 a long ramp that goes from shade to shade. The cartographer reports in the reply to F001 that other tone points only change the whole map at once, and that dividing floor-1, also in area groups of its own, changes nothing. Only test walls across the ways brought out the shades: hall #eac883, tunnel by 68/3 #edd095, exit tunnel #f3e1bb. So compose seems to take all floor that no wall parts as one area, and not to divide it along a slope. Right would be those shades, changing step by step on the slopes, with no line across the way. The cartographer's cuts for this map: (1003,1004)-(992,1014), (987,1027)-(976,1034), (937,1146)-(933,1158), (694,1339)-(702,1351), (660,1356)-(650,1370). Also in: G-8, H-8, G-9, H-9, F-10, G-10, E-11, F-11."}]
d['changes']=[
{"id":"F001","status":"withdrawn","why":"The fault is still there, but it is not the cartographer's: tone points and a divided floor were tried and change nothing. Its points are carried into the new finding for compose, 'Connected floor gets one tone, though it climbs from -34 to 16 yalm'."},
{"id":"F002","status":"fixed","why":"The arrow stands straight up from the end of the drawn way, its tip at about (748, 1224) under the last letters of the name, clear of the text and the grid line."},
{"id":"F003","status":"fixed","why":"wall-1 to wall-4 are small closed rings at the measured places, thin, with paper inside and no hole or pit fill; the ways round them are free."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of map 68/7, Aydeewa Subterrane

The arrow and the four columns are put right. Nothing is left for a role; one finding goes to the editors, for compose.

## What I am unsure of

- **One tone for all heights** (medium, compose). I saw the single tone in the finished map myself. That neither tone points nor a divided floor help, and that walls across the ways bring the shades out, is what the cartographer reports from its own tests; I did not repeat them. If it holds, other caves and dungeons with one connected floor should show the same fault.
- **The four columns in the big hall** are drawn now, by their size (W-08). The game map draws none, so an editor may still prefer them gone (M-03).
- **The round cave at (832, 1248)**: still no finding. The data flags water there and has no walkable floor in the middle, and the ground is darker than its rim, so it could be a shallow pool. The game map draws plain ground, and S-01 goes by that. Somebody who knows the place in the game could settle it.

## Drops with no line

The nine that `measure.py drops` still lists are thin columns in the north-east cave, narrow folds at the cave wall, and two slopes with an easier side, at (1181, 823) and in the small cave in H-8. None needs a line.
""")
