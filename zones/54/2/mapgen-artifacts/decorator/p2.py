import re
t=open('scratch/build.py').read()
t=t.replace("(268,1018),(310,1030),(372,1036),(424,1050),(446,1086),(442,1140),(458,1196),(440,1240),(398,1266),(388,1292),(410,1318)","(256,1022),(282,1060),(294,1104),(328,1146),(346,1196),(380,1240),(392,1290),(414,1318)")
t=t.replace("rm-f-paper rm-s-building\" data-layer=\"landmarks\"","rm-f-paper rm-s-decoration\" data-layer=\"landmarks\"")
for a,b in [("(1230,896,1240,952,5),(1224,928,1256,910,9)","(1228,898,1238,950,5),(1246,908,1254,934,8)"),
("(884,1160,924,1196,5),(900,1190,930,1172,8)","(884,1160,924,1192,5),(912,1164,932,1174,8)"),
("(1146,1322,1130,1376,5),(1126,1344,1158,1354,8)","(1146,1322,1130,1376,5),(1158,1342,1150,1364,8)")]:
  assert a in t; t=t.replace(a,b)
open('scratch/build.py','w').write(t)
import json
json.dump([
{"id":"outer-coast","for":["reviewer"],"text":"The four coast lines beyond the data (coast.north-west, coast.north-east, coast.south-west, coast.south) close off the land where the sea would otherwise end without a line (S-04, S-05). The first three follow the cliffs and caves of the zone's other maps loosely, as seen with mg view --of zone; the cove in the west at about (445, 1200) is simplified to one smooth coast. South of about y 1500 no data shows the shore: coast.south, and coast.south-west below about y 1330, are assumed.","applies_to":{"box":[0,430,2048,2048]}},
{"id":"sea-from-tint","for":["reviewer"],"text":"The brief says the game map shows no water, but it has a pale blue-grey tint on both sides of the path, and the data has sea there. So the sea is drawn.","applies_to":{"box":[704,608,1408,1632]}},
{"id":"stacks-and-wrecks","for":["reviewer"],"text":"The two rock stacks at (893, 684) and (946, 899), the four groups of ship timber and the planks at (1024, 768) are in the data but not on the game map. They are added to help the player find the way. The timber is simplified, not traced.","applies_to":{"box":[836,668,1260,1380]}},
{"id":"no-names","for":["reviewer"],"text":"The game map prints no name except the zone's title, so the only label is the exit to Talacca Cove. Its name stands left of the exit, because the coast leaves no room straight below it.","applies_to":{"box":[688,1430,920,1550]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 54/2, r0

There were no remarks and no findings.

- **Water**: one sea on both sides of the path, out to the edge of the map. Inside the two stone loops is sea; the closed rocks have none.
- **Coast**: four lines close off the land beyond the data.
- **Landmarks**: two rock stacks in the western sea.
- **Decorations**: four groups of ship timber, and the planks of the bridge to the west islet.
- **Stairs, one-way arrows**: none. The path has natural slopes only, and the ledge in the west chamber can be walked round.
- **Labels**: only the exit to Talacca Cove. The game map prints no other name.

## Unsure

- The outer coasts in the north and west follow the zone's other maps loosely. South of about y 1500, and in the south-west below about y 1330, no data shows the shore: those lines are assumed.
- The stacks, timber and planks are not on the game map. They can go if the map should stay closer to it.
- The exit arrow points south-south-west, as the exit's direction is south and the coast leaves no room for the name straight below. The tunnel itself bends east past the zone line.
""")
