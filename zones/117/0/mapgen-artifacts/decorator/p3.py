import json
s=open('scratch/gen.py').read()
for a,b in [("('h',1160,1264,.92,1),",""),("(4,600),(7,616),(8,628)","(5,600),(8,609),(9,628)"),("1126,914,1.08","1123,913,1.05"),("1153,920,.92","1158,920,.92"),("1139,946,1,0","1136,948,1,0"),("926,1358","923,1356"),("1121,1513","1123,1512"),("1142,1488","1148,1492")]:
    assert a in s,a
    s=s.replace(a,b)
open('scratch/gen.py','w').write(s)
H=[{"id":"crag-over-walls","for":["reviewer"],"text":"The Crag of Mea is drawn upright, as the game map draws it. It is stretched north so that its spire, horns and feet cover the outline of its real foot. It therefore lies on those walls on purpose, and hides a few px of the floor under its overhanging edge.","applies_to":{"box":[1096,586,1240,796]}},
{"id":"road-in-channel","for":["reviewer"],"text":"The pale road of the game map is drawn in its whole length, except on the four land bridges. Between the ledges of the channel the finished map shows the darker tone of the low floor instead of the light band, and only the open stretches read as a road.","applies_to":{"box":[836,580,1212,1144]}},
{"id":"tunnel-arrow","for":["reviewer"],"text":"The arrow to the Maze of Shakrami points north, because the covered way turns north past the exit and ends there. The direction in the brief is east.","applies_to":{"box":[1340,340,1520,600]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 117/0 Tahrongi Canyon, r0

No feedback and no open findings this round.

- **Crag of Mea**: drawn as on the game map, in the paper colour because the game map does not fill it with gold. It is stretched north to fit its real foot, and has the leader of the game map.
- **Road**: the pale road and its branch to the east, traced from the texture, with gaps at the four land bridges.
- **Mountains**: stencils inside the rocks the game map fills with ridges, fewer than it draws. The two notes of the earlier run (mountains that touch, the arrow to the Maze of Shakrami) were kept in mind.
- **Labels**: four exits, Crag of Mea, Ahropahgo Pass. The pass is wrapped in two lines, as one line crosses walls.
- **Left out**: trees and the large skeletons. The texture shows them, the game map does not. The map has no water and I found no stairs.

Unsure of:

- Between the ledges of the channel the road hardly shows in the preview.
- The Crag is a view from the south on a map seen from above, taller than on the game map.
- The arrow to the Maze of Shakrami points north, along the end of its way; the exit itself faces east.
""")
