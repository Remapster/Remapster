import json
new=[
{"role":"decorator","cell":"J-11/d1","box":[1332,1350,1360,1368],"ids":["drop-southeast","drop-east","drop-pinnacle-north","drop-pinnacle-west","drop-north"],
"severity":"medium","category":"wrong","title":"Five small red arrows stand where this zone has no drop",
"text":"These arrows came with the new original, where each marks a step in a tunnel. Four of those tunnels are gone here (handoffs gone-j10, gone-k7, gone-h8), so the arrows stand alone. drop-southeast at (1349,1360) lies on the open field of J-11 and K-11: the surface is an even -0.5 yalm from x=1325 to x=1353, so players look for a ledge that is not there. drop-east at (1552,987) in L-8, drop-pinnacle-north at (1104,955) on the line of I-7 and I-8 and drop-pinnacle-west at (1060,1104) in H-9 stand on bare land with no way near them; drop-pinnacle-north also touches the name Bearclaw Pinnacle (0 px, 3 are needed). drop-north at (1360,699) in K-5 is in the closed arm that is left of the tunnel from J-5 to K-6. That arm has no step: its floor goes from 75.6 yalm at y=688 to 77.25 at y=697 and stays at 77.25 down to the main tunnel at y=720, so people walk both ways, and the arrow points up the slight rise. Right: none of these five arrows (E-09, E-11). The two large ones, fall-west and fall-south, are right and stay. Also in: K-11, K-5, L-8, I-7, I-8, H-9."},
{"role":"decorator","cell":"I-7/d4","box":[1194,937,1236,951],"ids":["arrow-z05c-shaft","arrow-z05c-head"],
"severity":"medium","category":"wrong","title":"An exit arrow without a way or a name in I-7",
"text":"The brown arrow from (1196,944) to (1234,944) is that of an exit of the original, at the end of a tunnel of Bearclaw Pinnacle. This zone has neither the exit (place 11 of the brief) nor the tunnel (handoff gone-h8), and the map has no exit at all. The arrow stands alone on bare land beside the name Bearclaw Pinnacle and reads as a way out to the east. Right: no arrow there, shaft and head both gone, as the other exit arrows of the original already are (E-11)."},
{"role":"decorator","cell":"I-9/c2","box":[1060,1086,1278,1206],"ids":["mountain-middle-1","mountain-middle-2","mountain-middle-3","bearclaw-pinnacle","bearclaw-pinnacle-shade"],
"severity":"medium","category":"wrong","title":"The range in I-9 is drawn twice, one over the other",
"text":"The last run added mountain-middle-1, -2 and -3 because the original had no range south of the name Bearclaw Pinnacle (handoff middle-range). The changed original now has one there itself, bearclaw-pinnacle with bearclaw-pinnacle-shade, and this map has both. Their peaks and shades cross each other from (1060,1086) to (1278,1206) and make a dark tangle in which no peak can be made out. The game map shows one range there. Right: the original's drawing alone, bearclaw-pinnacle and its shade, as they are; mountain-middle-1, mountain-middle-2 and mountain-middle-3 go, since their reason is gone. The other ranges stay. Also in: H-9, J-9."}]
cov={
"S1":"the six holes and the tunnels under the field are gone; heights and texture show even ground; the outline follows the cliff foot",
"S2":"the field's east side and the mouth to the tunnel are open and join; nothing is left of the gone tunnels",
"S3":"the tunnel J-5 to K-6 and its closed arm match the height map; the red arrow drop-north in the arm marks no step (raised)",
"S4":"the gone tunnel of G-9 is out and the rest of the ridge tunnels are as on the original; the tone seams of F002 are still there",
"S5":"no tunnels or ways left, right as the data has none; the arrows drop-pinnacle-north and arrow-z05c are left over (raised)",
"S6":"the field in H-8 is closed on the east and south, as in the data; drop-pinnacle-west is left over (raised)",
"S7":"wall-13 closes the waterfall side cleanly; the name is in its place, but drop-pinnacle-north touches it (raised)",
"S8":"holes and tunnels under the field are gone, the ground there is unbroken; outline clean",
"S9":"nothing but the field's south-west edge, which follows the cliff foot; nothing to add",
"S10":"the east edge of the field is closed and even; the mountains stand clear of it",
"S11":"the side way in L-8 is closed by one clean wall and the way south is open; drop-east stands alone on the high land (raised)",
"S12":"the range is drawn twice, mountain-middle over bearclaw-pinnacle (raised); drop-pinnacle-west is left over (raised)",
"S13":"tunnels, holes and the way out of J-9 are gone and the field's edge is closed; the doubled range reaches in from the west (raised)",
"S14":"the gully ends in J-10 with a rounded foot, as in the data; drop-southeast stands on the flat field (raised)",
"S15":"the way south-west and its exit are gone; the field's own cliff closes the corner, as height map, texture and game map have it",
"whole":"fields, ledges, tunnels and names agree with the original but for the gone tunnels; no road, water or building differs. Left over from the new original: five red arrows and one exit arrow; the range in I-9 is doubled. No exits, so no exit names"}
d={"format":"remapster-review-delta/1",
"summary":"The walls, floors and tunnels match this zone at every place where it differs from the original. The changed original brought marks with it that do not belong here: five small red arrows and one exit arrow of tunnels that are gone or have no step, and a second range over the one in I-9. The tone seams on Thousandfall Ridge are still there, for compose.",
"remarks":{},"coverage":cov,"new":new,
"changes":[{"id":"F002","status":"open","why":"Still there: the dark strip at (787,1070) and the straight edges at about x=757 and y=1172. The surface is an even 175.6 yalm from y=1060 to 1086 at x=787, and falls alike at x=805 and x=860 south of y=1172. The original has one smooth tone there. For compose and the editors."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 253/0, Abyssea - Uleguerand (regeneration ticket #262)

- New, all for the `decorator`, all medium: five small red arrows without a drop (`drop-southeast`, `drop-east`, `drop-pinnacle-north`, `drop-pinnacle-west`, `drop-north`); an exit arrow without a way in I-7 (`arrow-z05c`); the range in I-9 drawn twice.
- F002 (`compose`) is still open: hard tone seams on the flat top of Thousandfall Ridge.
- The walls and floors are right at all 13 listed places.

## Routes

Walked near the spots only. The map has no exits, so the routes run between the fields.

- North field (I-5) to the east field (K-7), by J-5, K-5 and K-6: clear; raised the red arrow in the closed arm.
- North field (I-5) to the high fields (G-6), by H-6: clear.
- East field (K-7) to the south-east field (J-10), by L-8, L-9 and K-9: clear. The mouth in K-9 is narrow, but its lines are the original's; `reach` flags it, no finding.
- South-east field, from J-10 round the gully to K-11: clear; raised the red arrow on the flat ground of J-11.
- South-east field (I-10) to the south field (G-11), by I-11 and H-11: clear. The south field's old way out in F-12 is closed.
- High fields (G-7) to the field in H-8, by G-8: clear, a dead end closed all round; raised the arrows east and south of it.
- High fields over Thousandfall Ridge, down to the west field (E-8) and the south field (G-10): both drops have their red arrow; the seams of F002 look like edges on the way.

## Checks

- `lint` and `doors`: only what the approved original has too. `leaders`: the same.
- `labels`: Bearclaw Pinnacle touches `drop-pinnacle-north`; it goes with that arrow.
- `drops`: 885 beside walked floor without a line. I read only the 40 tallest and did not check them one by one; by their places and heights they look like high land behind the cliffs, which the data calls walkable.

## Unsure of

- Whether players can get into the tunnels of Thousandfall Ridge: that depends on the doors _711 to _717, which the data does not tell. If they are shut, the tunnels would have to go (E-11). They stay as on the original.
- The range in I-9: I ask to keep the original's drawing, as the ticket says its changes stay. The game map's range is a little wider to the east than that drawing.
- The frozen waterfall in H-8 (door _718) is drawn closed. I did not look at it in 3D again; the earlier review did, and found rock behind the ice.
""")
