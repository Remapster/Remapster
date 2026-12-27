import json
b=["decorator","reviewer"]
H=[
{"id":"west-road-closed","for":b,"applies_to":{"box":[268,784,412,852]},"text":"The exit at C-7 is gone. wall-101 closes the road at the mouth of the cloth tunnel, where the walkable floor stops. The road behind is taken out, floor and walls (E-11), though the pictures and the game map still show it. No barrier is visible in 3D. No name, arrow or decoration belongs west of the wall."},
{"id":"south-road-closed","for":b,"applies_to":{"box":[1324,1764,1364,1880]},"text":"The exit at K-14 is gone. wall-103 closes the road at the mouth of the cloth tunnel, where the walkable floor stops. The road behind is taken out, floor and walls (E-11), though the pictures and the game map still show it. No barrier is visible in 3D. No name, arrow or decoration belongs south of the wall."},
{"id":"gate-closed","for":b,"applies_to":{"box":[190,1648,288,1680]},"text":"The exit at B-13 is gone. The wall runs across the archway at x 283 (wall-tbc5ee), and the stairway behind is taken out, floor and walls (E-11). The steps at about x 256 to 272 lie behind the wall and go too. The steps in front of the terrace, at about x 304 to 312, can be reached and stay."},
{"id":"canal-passage-end","for":b,"applies_to":{"box":[950,387,1046,500]},"text":"The exit at H-4 is gone, and a shut stone door fills the mouth of its covered way. wall-105 closes the hillside at the door, and the covered way behind is taken out (E-11), with its group canal-passage. No stairs, name or arrow belong there. The data counts the floor behind the door as walkable, but as a piece that does not join the floor outside. If an editor knows that the door opens in the event, the covered way must come back."},
{"id":"manors-unchanged","for":b,"text":"Rows 1 to 6 of the brief's table change nothing in the drawing. What is gone there is the inside of the manors and of the large house at K-6. The game map fills these with gold (R-06), so no inside was drawn. Nobody can enter them here: their names are for the decorator to judge by N-15."}]
json.dump(H,open('out/handoff.json','w',encoding='utf-8'),indent=2)
open('out/report.md','w',encoding='utf-8').write("""# Report: 187/0, round r0

For the ticket (#350): what lies behind the four closed ways is left out (E-11). No findings and no feedback. The rest of the drawing is as it was.

## Changed

- **C-7, road west**: ends at the wall at the tunnel mouth. The road behind is gone, floor and walls.
- **K-14, road south**: the same.
- **B-13, gate**: the wall runs across the archway. The stairway behind is gone, floor and walls.
- **H-4, covered way**: a shut stone door fills its mouth, so the whole covered way is gone. A new wall closes the hillside at the door (wall-105).

No paler wall is left in the drawing.

## Left as it was

- **E-7, K-6, K-7, G-3, E-5, K-5** (rows 1 to 6): the gone pieces are the insides of buildings that are gold on the game map (R-06). None was drawn. Their names are the decorator's.
- **Heavens Tower**: the short way in from the ring can be walked up to its shut door, so it stays.
- `svgq finish` still lists islands and drops. The islands come from ledges of the original. The drops were not gone through, as the original is approved.

## Unsure

- **H-4**: the data counts the floor behind the door as walkable, but not joined to the floor outside. If the door opens in the event, the covered way must come back.
- **C-7, K-14, B-13**: nothing visible blocks the way in 3D. The walls stand where the walkable floor stops.
""")
