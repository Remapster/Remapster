import json
json.dump([
 {"id":"lifts-plain","for":["reviewer"],"applies_to":{"box":[830,830,1218,1218]},
  "text":"By E-10 the five lifts are plain platforms with the label Elevator. The inset squares and the small circle of the last run are gone on purpose, so decor.svg has no shapes. The game map draws no lifts and prints no names; that these are lifts comes from the brief."},
 {"id":"elevator-lettering","for":["reviewer"],"applies_to":{"box":[830,830,1218,1218]},
  "text":"The five labels have the type building, not door as in the last run, because the picture of E-10 shows Elevator in upright letters. The text of the style guide names no type for a lift. The other maps of the zone should use the same one (Z-01)."},
 {"id":"hall-lift-leader","for":["reviewer"],"applies_to":{"box":[934,934,1045,1045]},
  "text":"The leader of lift.hall crosses the platform's edge, which is the lift's own, and the hall's wall, the one line more that N-11 allows. The leaders report says it runs along wall-te09d0 for 16 px; in the preview it only crosses that shape twice, nearly square, and runs along no line."},
 {"id":"hall-not-plain-circle","for":["reviewer"],"applies_to":{"box":[964,964,1084,1084]},
  "text":"The game map draws the round hall as one plain closed circle. The drawing shows the ledges, bridge, platform and pit that are there, as the cartographer handed on. No second circle is laid over it: it would close the seven passages."}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator's report, map 9/4, round r0

There were no remarks and no open findings. The ticket asks for the style guide of today; in the decorator's files that meant:

- Lifts (E-10): the marks on all five are taken out. Each is a plain platform now.
- Labels: "Lift" is now "Elevator", in upright letters as in the picture of E-10 (type building, before: door).
- The four outer labels keep their places. The one of the round hall moved about 10 px west and 5 px up, so that the larger letters keep clear of the grid line. Its leader is bent anew and ends in the middle of the platform.
- decor.svg has the classes of today and no shapes. The game map shows no landmarks, water or names here, and the brief lists no water.
- The pit in the hall is filled by compose; it has no arrow (W-12).

F001 of the earlier run still holds: the lift in the hall has its label.

Unsure of:

- The type of the lift labels. The style guide shows the letters but names no type. The other maps of Pso'Xja should look the same; they cannot be seen from here.
- The leaders report still flags the hall's leader as running along a wall for 16 px. In the preview it only crosses the platform's edge and the hall's wall.
""")
