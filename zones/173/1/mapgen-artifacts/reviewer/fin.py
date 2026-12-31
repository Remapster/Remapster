import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The sides of the ways past the exit and the three passages are solid and fade out, as the ticket asks (E-02). The pond colour, the hall steps and the giant clam are as the feedback wants them. All ways are open; one low finding: the two free-standing rocks in the hall are stencils, not closed outlines."
d["remarks"]={"decorator:pools-pond-colour":"followed","decorator:hall-steps":"followed","decorator:giant-clam-stencil":"followed"}
d["new"]=[{"role":"cartographer","cell":"D-9/d3","box":[522,1105,572,1165],"ids":["floor-1","outcrop-1","outcrop-2"],"severity":"low","category":"design",
"title":"The two free-standing rocks in the hall have no closed outline",
"text":"Two rocks stand free on the low hall floor and people walk round them. The height map shows one at x 523-544, y 1106-1123 and one at x 544-571, y 1141-1164, both rising up to about 5 yalms over a floor at about -0.5. They are drawn as the rock stencils outcrop-1 and outcrop-2. The dungeon page (W-08, 2026-12-30) asks for a closed outline with bare paper inside for such a rock from about 10 px across, also where the game map leaves it out. Right: a closed natural wall line round each rock in its true shape, with its floor taken out of floor-1; the way between the south-east rock and the hall wall at (566, 1172) stays open. Once the outlines are there, the decorator takes out outcrop-1 and outcrop-2, as its handoff outcrops-as-outlines offers. The low mounds, such as the one at (490, 1200), get none."}]
d["changes"]=[{"id":"F009","status":"fixed","why":"All three pools have the class rm-f-pond and show the greener colour; shapes and thin edges are as before."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of the run for ticket #770, map 173/1

The map has what the ticket asks for: the sides of the way past the exit to Zeruhn Mines (O-7), and of the ways to maps 2, 3 and 4, are solid and fade out (E-02). The only dashes left are the hall's edges under the two rock bridges, where they belong (F-07). The three new remarks are followed and F009 is fixed. One new finding, low: the two free-standing rocks in the hall are stencils, where the dungeon page now asks for closed outlines (W-08).

## Routes

- Zeruhn Mines to the main hall: O-7, N-6, M-6, L-7, K-8, J-8. Open all the way; the new steps in J-8 read as steps, not as a wall.
- Main hall to map 2: I-8, G-9, E-9, D-9, C-9, B-9, A-9. The hall runs on under both bridges; the way between the two pits is open.
- Zeruhn Mines to the south ledge and the spring cave: K-8, K-9, J-9, I-10, H-9, G-9, F-9, E-9, F-10. Open; the cave is a dead end with pools and the clam.
- South ledge to map 3: F-9, over the bridge at F-8/G-8, E-8, D-8, C-8. Open; the bridge reads as a bridge.
- North ledge to map 4: D-8, D-9, C-9, over the bridge at B-9/C-9, B-10, C-11. Open.
- Ledges down to the hall: no red arrow, as the steps in J-8 lead back up from the same hall (E-09); `stops.geojson` has a way back for every drop.

## Unsure of

- **The severity of the rocks**: the map shows a rock at both places, so nobody goes wrong; I kept it low. The loop can then end with the outlines not drawn.
- **A small stone at I-9**, (1164, 1119): about 10 px across and 2 yalms high, just at the limit of W-08. I did not raise it.
- **The other maps of the zone**: Bev's remarks compare the pools, steps and clam with them; they are not in this folder, so I could not.

Reports: lint, reach, labels, leaders and decor-check are clean. The doors report's `_4t0` is the giant clam and needs no opening. The drops report lists 46 spots without a line, 4 of them with a line just off. The other 42 are 2 yalms or less. I read the list and did not go to each spot.
""")
