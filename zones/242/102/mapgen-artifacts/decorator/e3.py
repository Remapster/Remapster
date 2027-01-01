import json
s=open('scratch/gen.py').read()
i=s.index("nr.append(P('counter.shelf'");j=s.index("\n",i)+1
s=s[:i]+s[j:]
s=s.replace("L1152,835 L1149,844","L1149,834 L1145,843").replace("(962,819)","(957,819)")
open('scratch/gen.py','w').write(s)
json.dump([
{"id":"exit-label-by-hand","for":["reviewer"],"text":"The label Windurst Walls has no zone line behind it: exits.json is empty and the brief gives the exit as set by hand. It is there under E-04, at the south gate.","applies_to":{"box":[860,1784,1190,1930]}},
{"id":"stops-drops","for":["reviewer"],"text":"The two drops of stops.geojson, 0.7 yalm long with a fall of 31.5 yalm, lie at the south turrets and lead out of the hall's floor to nothing drawn. They look like errors of the data, so they have no arrow.","applies_to":{"box":[810,1465,1240,1495]}},
{"id":"root-leans","for":["reviewer"],"text":"Only the foot of the great root is drawn. In the game it leans out over the stairs down to the Basement; drawn whole it would hide floor people walk on.","applies_to":{"box":[1222,1077,1340,1170]}},
{"id":"low-steps","for":["reviewer"],"text":"The single thin curves in the hall are real steps of about 0.3 yalm: the raised edge round the hall, the two steps at the south gate and the platform by the root. They are no flights, so each is one line. The steps at the north door and at the counter are left out as door steps and steps in a room (F-08).","applies_to":{"box":[700,920,1345,1545]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Heavens Tower (242/102), decorator, r0

First round: no findings, no remarks. There is no game map, so shapes come from the texture map, the height map and the 3D view.

- Water: the round basin and the two basins before the fireplaces, in the pond colour. The round one has its stone rim and the ring of light in its middle.
- Stairs: the long spiral up to the Second Floor, the flight down to the Basement, and the low steps in the hall floor as single lines.
- Landmarks: the foot of the great root with the broken paving beside it, and the tops of the three turrets.
- Decorations: the eight sunken squares in the paving; in the north room the counter, a cabinet and two plants.
- Labels: Windurst Walls at the south gate. Passages get no name (E-04), and no file here names any other place.

## Unsure

- The rings in the foot of the root are a simplification, to say "a trunk stands here". The root's lean over the stairs is not shown.
- Treads are about 5 px apart by the rule; the real ones are wider, so the lines are more than the steps.
- The two drops in stops.geojson look like errors of the data and have no arrow.
- The flights stop where this map's floor is cut; the short pale pieces past the cuts have no treads.
""")
