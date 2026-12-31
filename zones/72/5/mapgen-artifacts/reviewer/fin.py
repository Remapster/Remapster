import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads like the game map, with true doorways, stairs and ledges. The three changed remarks are followed: nine more thick columns, six teleporter stencils, no arrows at the hall ledges. Two low questions are left for the editors: whether the three window courts nobody can reach get paler lines, and which spot the portals to Aht Urhgan Whitegate stand on."
d['remarks']={k:"followed" for k in ("cartographer:upper-floor-columns","decorator:no-drop-halls","decorator:platform-stencil")}
d['new']=[
{"role":"data","cell":"H-6/a1","box":[897,709,1023,772],"ids":["wall-9","wall-11","wall-12"],"severity":"low","category":"design",
"title":"Do the three window courts nobody can reach get paler lines (F-03)?",
"text":"The low end of each great hall, beyond the ledge, is about 2000 square yalms that nobody reaches: the brief lists all three as out of reach, and remark no-drop-halls says that nobody can drop or climb there. With the arrows gone nothing on the map tells a player so, as the courts have walls at full strength. F-03 gives a part nobody can reach lines at half opacity, but only when the game map also leaves it without floor colour. Here the game map colours it like the rest of the hall, so one of the two signs holds and an editor decides. If yes: the walls round each court, in wall-9, wall-12 and wall-11, become pieces of their own with data-unreached, together with the two columns in each; the ledges ledge-119, ledge-120 and ledge-121 and the walls of the upper halls stay full. If no, the map is right as it is. Also in: G-6, G-11, H-11, J-8, J-9, K-8, K-9."},
{"role":"data","cell":"K-9/a1","box":[1312,1055,1360,1135],"ids":["teleport-name.whitegate"],"severity":"low","category":"correctness",
"title":"Are the portals to Aht Urhgan Whitegate the platform the name points to?",
"text":"The leader of the name ends on the platform at (1349, 1088). The table of exits has two Runic Portals to that zone, at (1351, 1061) and (1351, 1129), 27 and 41 px from it. The four teleporters of the same table lie only 5 to 6 px from the middle of their platforms. So the two portals may be other spots than the platform, one on each side. The places are set by hand and not exact, and the data here shows nothing else that settles it. Somebody who knows the hall should say. If the platform is meant, the label is right as it is; if not, its leader ends at the right spot. Also in: J-9, K-8."}]
d['changes']=[{"id":"F005","status":"fixed","why":"All nine columns are drawn at the places of remark upper-floor-columns, as small closed built outlines of the size of those beside the balconies, without a hole mark and clear of all lines. The 3D view confirms the thick column at (960, 896) and a thinner one in the twin chamber at (960, 1280), so that one stays undrawn."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of 72/5 (regeneration ticket #786)

All 28 cells looked at. The three changed remarks are followed: nine more thick columns, six teleporter stencils, no arrows at the hall ledges. F005 is fixed. Two new low questions go to the editors; nothing goes back to a role.

## Unsure

- **The three window courts (new question).** Nobody can reach them, but the game map colours them as floor. By F-03 an editor decides whether their walls get paler.
- **The portals to Aht Urhgan Whitegate (new question).** The name points to the platform in the east hall. The two portals in the table of exits lie 27 and 41 px from it, so they may be other spots.
- **The third entry to Aht Urhgan Whitegate, (1180, 1105).** It is the marker assault_seal, set by hand, with no word on a portal. No name there seems right to me.
- **Doors _20r and _20s.** The 3D view shows level floor and candle stands, so no lift is drawn.
- **The four columns of the east hall.** Their bases are drawn as thin decoration. By the cartographer's figure the columns are under the 9 square yalms of W-08; I did not measure them again.

## Routes

The map has no exits and no passages, so the routes start at the teleporters.

- North-west teleporter (G-8) to the north hall (H-6), by G-7 and H-7: open; the hall ends at the ledge, see the question on the courts.
- North-west teleporter (G-8) to the west chambers (E-8, E-9), by F-8 and back by F-9 and F-10: open.
- West teleporter (G-9) to the north-west and south-west ones (G-8, G-9): open.
- North-west and south-west teleporters to the north-east and south-east ones (H-8, H-9), by the stairs, and between those two: open.
- South-west teleporter (G-9) to the south hall (H-11), by G-10 and H-10: open; the hall ends at the ledge as in the north.
- North-east teleporter (H-8) to the east hall (J-8), by I-8, I-7 and J-7: open; the side chamber in I-7 is a dead end, as on the game map.
- South-east teleporter (H-9) to the east hall (J-9), by I-9, I-10 and J-10: open; the side chamber in I-10 is a dead end, as on the game map.
- East hall to its west corridor (I-8, I-9): ends at a wall on purpose, at a closed door (west-stair).

## Checked and fine

- svgq lint, labels, leaders and decor-check are clean. reach lists only the four places that handoffs call meant.
- svgq doors lists twelve doors: ten are doorways of true width, open in the pictures, and two are _20r and _20s.
- svgq drops lists only steps of 1 yalm: the shelf along the great windows and the feet of platforms and columns.
- The game map has no landmarks, and its one name, Nyzul Isle, is in place.
- gone.md lists only the old platform drawings, which the stencils replace.
""")
