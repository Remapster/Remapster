import json
R=["decorator","reviewer"]
h=[
 dict(id="west-road-closed",**{"for":R},text="The exit at C-7 is gone. The walkable floor stops at the mouth of the cloth tunnel, so wall-101 closes the road there. The road behind stays as floor nobody reaches, with paler lines. No barrier is visible in 3D: the place of the line comes from the walkable floor. No exit label here.",applies_to={"box":[268,784,412,852]}),
 dict(id="south-road-closed",**{"for":R},text="The exit at K-14 is gone. The walkable floor stops at the mouth of the cloth tunnel, so wall-103 closes the road there. The road behind stays, with paler lines. No barrier is visible in 3D. No exit label here.",applies_to={"box":[1324,1764,1364,1880]}),
 dict(id="gate-closed",**{"for":R},text="The exit at B-13 is gone. The walkable floor stops in the archway, so the wall runs across it (wall-tbc5ee). The stairway behind stays, with paler lines, and ends at x 192 as in the original. Steps lie behind the wall at about x 256 to 272, and in front of the terrace at about x 304 to 312.",applies_to={"box":[190,1648,288,1680]}),
 dict(id="canal-passage-end",**{"for":R},text="The exit at H-4 is gone. The covered way now ends at a dashed line of its own class (wall-104). A shut stone door stands across its mouth at about 1035,398. The brief counts the floor behind it as walkable, so it is drawn as an ordinary covered way; whether the door opens in the event is not known.",applies_to={"box":[950,387,1046,500]}),
 dict(id="manors-unchanged",**{"for":R},text="Rows 1 to 6 of the brief's table change nothing in the drawing. The gone walls, floors, steps and room pieces belong to the manors, which the game map fills with gold (R-06), so no inside is drawn there.")]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: 187/0, round r0

No findings and no feedback. The drawing is the original's; only the four gone exits changed.

## Changed

- **C-7, road west**: closed at the tunnel mouth, where the walkable floor stops. The road behind stays, with paler lines.
- **K-14, road south**: the same.
- **B-13, gate**: the wall runs across the archway. The stairway behind stays, with paler lines.
- **H-4, covered way**: its floor is now the map's own up to its end, and a dashed line closes the end.

## Left as it was

- **E-7, K-6, K-7, G-3, E-5, K-5** (rows 1 to 6): the gone pieces belong to the manors, which are gold on the game map, so their inside is not drawn (R-06).

## Unsure

- Nothing visible blocks the two roads or the archway in 3D. The closing lines follow the walkable floor.
- A shut stone door stands at the mouth of the covered way at H-4. The brief counts the floor behind it as walkable. If the door never opens in the event, the way should have paler lines (F-03).
- The stairway behind the gate ends square at x 192, as in the original.
""")
