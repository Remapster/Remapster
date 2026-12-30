import json
R=[
{"id":"F003","reply":"fixed","text":"The name is now wrapped, Quicksand / Caves / Map #1, set to the right in letters at about x 1003 to 1188, y 968 to 1084. It is clear of both pits, the court and the tunnel, between the grid lines y 960 and 1088. I did not take the one-line place at 1125,1027: a leader from the mouth has no room there, and on one height with Cloister of Tremors the two names read as one. The box check still reports the box; the letters are clear on the preview.","changed":["exit.zone_line:z36a"]},
{"id":"F004","reply":"fixed","text":"North-east: 33 px lower, between y 704 and 832, right above the arrow, whose tip has about 17 px free. South: box 890,1391 to 1190,1469, between y 1344 and 1472. It is 10 px higher as you measured, and also moved right for its leader.","changed":["exit.zone_line:z366","exit.zone_line:z368"]},
{"id":"F005","reply":"fixed","text":"The three arrows are gone. Each name has a slanted leader to its mouth in the sunken court, which crosses one line. The leader of z368 starts at the east corner of the mouth, 979,1236, as you gave it, so svgq.py leaders says that it starts on a stroke. Cloister of Tremors moved to the west side of the court, as from every other side its leader would cross two lines or more. The west, north, east and north-east arrows stay.","changed":["exit.zone_line:z36a","exit.zone_line:z36c","exit.zone_line:z368"]},
{"id":"F002","reply":"fixed","text":"The edge is now a curve through the same points. It lies on decorations, above the floor, so that the straight hole in floor-1 does not cut it, and it covers the hole's rim. The water reaches about 2 px under the floor all round. At zoom 12 no paper shows.","changed":["pond.garidav","pond.garidav.edge"]}]
json.dump(R,open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator, map 114/0, regeneration run, round r0

The ticket asks for exit names whose second line, the map's number, stands clear. No remarks were open.

## Changed
- F003, the middle Quicksand Caves: wrapped and set to the right of the sunken court. Name and number are clear of the sand pits, the court, the tunnel and the grid lines.
- F004, the north-east and south Quicksand Caves: each stands between two grid lines, with its number.
- F005, the exits under the desert: the middle and south Quicksand Caves and Cloister of Tremors have no arrow on the sand any more. A leader takes each name to its tunnel's mouth. Cloister of Tremors moved to the west side of the court.
- F002, the pond: its edge is a soft curve through the same points, and the water reaches a little under the floor.

Everything else is as it was: palms, tent, boulders, steps, and the names of the other exits, the outpost and the oasis.

## Unsure of
- The leader of the south Quicksand Caves is long, about 155 px. Inside the cliffs I found no place for the name that does not seem to name another tunnel.
- Its leader starts at the corner of the tunnel's mouth, on the end of the wall. From the middle of the mouth it would cross two lines.
- The middle of the map is fuller than before: Cloister of Tremors, Quicksand Caves and The Oasis of Garidav stand round one court.
- `svgq.py labels` and `svgq.py leaders` still report the middle Quicksand Caves. They measure one box round all its lines; the letters are clear.

## From before
- The small rocks near 1140 720 and the fallen stones at the middle court are left out: the game map does not show them.
''')
