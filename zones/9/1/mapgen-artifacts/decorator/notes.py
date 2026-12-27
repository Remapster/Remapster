import json
h=[
{"id":"lift-leader","for":["reviewer"],"text":"The leader of the label Elevator crosses the lift's ring and one ledge (both ledge-t75f54) and the wall point between the east and south wings (wall-tf4a2a), so the leaders report marks it: more than N-11 allows. The name does not fit in the hall. The ways out to the other sides cross as much or run close along walls; other angles to the south-east give the same report.","applies_to":{"box":[1020,1020,1210,1136]}},
{"id":"lift-plain","for":["reviewer"],"text":"The thin circle that marked the lift @090 is gone on purpose: by E-10 a lift is a plain platform with the label Elevator. The ring's edge is the pit's line, the cartographer's.","applies_to":{"box":[1004,1004,1044,1044]}},
{"id":"stairs-end","for":["reviewer"],"text":"The second flight goes on to about x 1398 in the data. Its lines stop at x 1372, because compose fades the floor and walls from about x 1376 but not the stairs, and lines past that stood on bare paper.","applies_to":{"box":[1344,880,1400,912]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 9/1, run of 2026-12-27, round r0

No findings or feedback were open. The ticket asks for the style guide of today; what changed in my files:

- Stairs (F-08): the passage to Beaucedine Glacier has its two flights, x 1229 to 1329 and x 1347 to 1372, with the landing between them plain. Heights measured along the passage; steps seen in 3D. The lines are 5 px apart, fewer than the real steps.
- Lift (E-10): the label reads "Elevator" in place of "Lift", and the thin circle is gone.
- Exit (E-05): the arrow starts at x 1400, just past the end of the drawn road, and is 116 px long. The name keeps the place where the game map prints it.
- Pit in the round hall: nothing of mine on it; compose fills it (W-12).
- The earlier note on the spelling "Beaucidine" is taken out: exits.json and the brief now have "Beaucedine".

The game map shows no water, no landmarks and no other names. The chambers stay empty.

Unsure of:

- The leader of "Elevator" crosses the ring, a ledge and a wall point, more than N-11 allows. I found no clearly better way out of the hall.
- The second flight is drawn shorter than it is, since stairs do not fade with the passage.
- Whether people can cross the gap in the round hall in play. Nothing is drawn to say so.
''')
