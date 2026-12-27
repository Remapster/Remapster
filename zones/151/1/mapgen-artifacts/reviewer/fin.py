import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map now follows today's style guide: straight walls at laid floor, an uneven wall and natural ground in the great hall, filled rocks, fading passages and a clean exit label. It matches the data and the game map, and every way is open. Two small blemishes are left: the statue ring crowds the main arch, and one narrow door shows as wide as its corridor."
d['coverage']['I-8']="corridors, corners and north-east octagon joined and open; the narrow door at (1184,1043) shows as wide as the corridor, raised"
d['new']=[
{"role":"decorator","cell":"G-8/d4","box":[922,1048,938,1064],"ids":["statue-hall-plinth","statue-hall"],"severity":"low","category":"correctness","title":"The statue ring crowds the main arch into the hall",
"text":"statue-hall-plinth has a radius of 6 px and is about 14 px wide with its line, as wide as the corridor that leads to it. On the whole map it reads as a plug in the main way in. The stone the statue stands on is an octagon only about 8 px across (x 926 to 934, y 1052 to 1060 in the texture and the height map), and people walk past it on both sides. Right would be the same ring at that size, radius 4 px round (930,1056), with a dot of about 1.5 px. The ring in the small room, statue-room-plinth, fits its raised stone and stays."},
{"role":"cartographer","cell":"I-8/d3","box":[1174,1036,1194,1048],"ids":["wall-t28eff","wall-t60f8a","wall-1","wall-t57526"],"severity":"low","category":"correctness","title":"The narrow door shows as wide as its corridor",
"text":"Door _470 at (1184,1042) is 8 px wide, x 1180 to 1188, and the corridor 12 px (R-06). In drawing.svg wall-t28eff and wall-t60f8a reach 2 px into the way to show it, but the finished map has lost both ends: the opening is as wide as the corridor behind it. compose cuts an end that sticks out up to 4 px past another line (W-04). Right would be a step on each side that is part of the wall's own line, for instance wall-1 going from (1178,1039) to (1180,1039) and down to (1180,1043) where it meets wall-t28eff, and the same mirrored at x 1188 for wall-t57526 and wall-t60f8a. The way stays open."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"all six rocks have an even rock fill right up to the outline; they read as solid and are lighter than a hole or pit"},
{"id":"F002","status":"fixed","why":"all three passages run on about 32 px past the edge of the data and fade out softly, ends open"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 151/1

- The ticket's points are met: walls, floors, exits, rocks and the label follow the style guide of today. The map has no hole or pit; the trap door is plain floor (R-07).
- Two low findings: the statue ring in the main arch is bigger than its stone, and the narrow door at (1184, 1042) shows as wide as its corridor.
- Unsure: the front of the rock platform under the hall statue drops about 2 yalm over 2 yalm and has no line. W-05 could ask for one. I left it out, as people walk round it and a line there would look like a wall across the way in.
- Unsure: the game map draws neither the six rocks nor the two statues. I kept them, as the heights and the 3D view show them and people walk round them.
- Tool lines judged and not raised: the five "doors" without a line are the trap door and small fittings beside the real doors; the drops without a line are rock pillars and wall feet whose line is a little off, and door lintels; the six rock fills touch their outlines on purpose.
""")
