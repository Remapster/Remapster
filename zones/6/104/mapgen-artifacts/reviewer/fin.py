import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear, simple map: one ice tunnel from the exit to Uleguerand Range up to the arena, with the crevasse behind it. Walls, pit, exit, label and arrow are right. Only two steep steps in front of the wall, one in the arena and one in the tunnel's bend, have no ledge line."
d['coverage']['I-5']="arena open to the tunnel in the south-east; wall-5 lies on the unseen wall of stops.geojson. The steep step along the east side, 1.9 yalm, has no line: raised"
d['coverage']['I-11']="north wall on the rock's edge, joins wall-1 cleanly; no bar at the rock lump, as the surveyor asks. The west end of the step without a line at the bend reaches in here at d2 and d3: raised in I-5's finding"
d['coverage']['J-11']="wide bend, open both ways; wall-8 and wall-tc4510 at the foot of the rock. The step in front of wall-1, 1.0 to 1.6 yalm, has no line (see the finding in I-5). The bank near (1235, 1470) is a smooth rise and rightly has none; the frost shrub is no landmark"
d['new']=[{"role":"cartographer","cell":"I-5/c2","box":[1140,568,1162,632],"ids":["wall-6","wall-1"],"severity":"medium","category":"missing",
"title":"Two steep steps in front of the wall have no ledge line",
"text":"Handoff soft-banks calls these banks smooth, but the full-size height map shows a flat foot, a steep face and a flat top, too steep to walk up (W-05). "
"1) Arena, east side: at y 600 the ground is 172.1 yalm at x 1154 and 174.3 at x 1160, about 2 yalm up within 0.7 yalm. The shelf on top is 15 to 20 px wide as far as wall-6, so the exception for a shelf of up to 10 px does not hold. "
"Right: a ledge line along the face, about (1144,570), (1150,577), (1157,586), (1158,612), (1153,627), from wall-5 southwards, ending in the open near y 630. South of that, at y 640 to 650, the rise is a smooth slope and stays open. "
"2) Also in: J-11, I-11. In the bend, in front of wall-1: 189.0 to 190.6 yalm within about 8 px at (1211,1406), and 188.8 to 190.1 at (1224,1391); the shelf behind it is 14 to 18 px wide. mg view from (1250,1430) to the north-west shows it as an upright step. "
"Right: a line about (1193,1414), (1203,1412), (1211,1406), (1217,1400), (1224,1392), tapering at both ends where the step runs out. "
"Keep the shelves as floor, and keep wall-6 and wall-1 where they are. No red arrow at either: a slope beside each leads up to its shelf. The bank near (1235,1470) rises gently and needs no line."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 6/104, Bearclaw Pinnacle

All 24 cells looked at. One finding, medium, for the cartographer: two steep steps without a ledge line.
reach, lint, doors, labels, leaders and decor-check raise nothing. Of the three drops listed, one lies past the exit in the part left out, and two are rock behind the drawn wall.

## Routes

- Exit to Uleguerand Range to the arena, by H-11, I-11, J-11, J-10, J-9, J-8, J-7, J-6, I-5: open all the way, no line across. Raised: the step in the bend (J-11, I-11) and the one at the arena's east side (I-5).
- Arena to the crevasse, by I-5, I-4, H-4, G-4, F-4: wall-5 closes the way, and the pale lines behind it say that nobody gets there. Cleared up: the data has an unseen wall there.
- Arena back to the exit: the open, fading end, the arrow and the name make the way out clear.

There is no game map to lay beside this one.

## Unsure of

- The unseen wall in the data ends at (1133, 570). The rock step begins only near x 1142, so about 1 yalm of level ice lies between them. The cartographer closes it with wall-5. If people can slip through in the game, the ground behind is reached, and the crevasse may need another look. Nobody has tried it.
- The map ends at exit z066, whose box spans the whole tunnel. That the tunnel beyond is never walked comes from the data only.
- The line under the title, "Map #5 - West Entrance", comes from zone.json. I could not check it here.
""")
