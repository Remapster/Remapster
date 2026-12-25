import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The west way of 42/1 is now closed at its end, like the dead ends of 42/2 and 42/3. Nothing else changed on the maps, and the passages still meet. Nothing is open.",
"new":[],
"changes":[{"id":"F001","status":"fixed","why":"On the map, solid walls run along both sides of the west way and join round its end at (882,1146), (888,1160), (898,1166), on the edge of the walkable floor. The floor is plain, with no fade and no seam, as at the dead ends of 42/2 and 42/3."}]},
open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 42

F001 is fixed: the west way of 42/1 is closed at its end. No new findings.

## Unsure of

- **Two shut gates, for the editors.** In 3D a shut gate stands at the mouth of the west way on 42/1, about (945,1100), and another in the north tunnel on 42/3, about (1115,877). The game map has a line across the way at both. Our maps show both ways open, with no line. I did not raise it: both maps do it alike, and the data does not show whether the gates open in the event. If they stay shut, T-04 asks for both ways to be drawn closed there. The other gates I looked at stand open.
- **A correction to r0.** F001 said that people can walk in the west way. That came from the walkable floor alone; I had not seen the gate. Whether players get past it is not known.
- **The foot of the shaft stairs on 42/1**, about (1065,1074): the solid line across it is the ledge of the ring, about 14 yalms higher (F-07). A player could still read it as closed.
- **The channel west of the walkway on 42/2**, about (718,1152) to (762,1152): it fades out open, as the game map draws it. I did not find out whether people can get there.
""")
