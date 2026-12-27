import json
p='scratch/build.py';s=open(p).read()
s=s.replace("add('south-half','crates','decorations',D,rect(937,1152,947,1163))","add('south-half','crates','decorations','rm-f-paper rm-s-detail',rect(936,1151,945,1161))")
s=s.replace("'949,1140 949,1162',","'951,1138 973,1138',").replace("'949,1167 956,1167'","'951,1167 957,1167'")
s=s.replace("add('south-half',f'rope.{i+1}','decorations',T,","add('south-half',f'rope.{i+1}','decorations','rm-s-detail',")
open(p,'w').write(s)
d=json.load(open('out/labels.json'))
for l in d['labels']:
    l['arrow']['gap']=50; l['label']['offset']=[(v>0)*150-(v<0)*150 for v in l['label']['offset']]
    l['note']='exits: Caedarva Mire (79), the text of exits.json; arrow and name moved in to start at the bend of the road, on the side where the game map prints them'
json.dump(d,open('out/labels.json','w'),indent=2)
H=[
{"id":"harbour-coast","for":["reviewer","cartographer"],"meant":True,"text":"The coast beyond the harbour walls comes from the height map at water level: the cliffs in the west, the rock in the east and the islets. Four pieces are joined up by the decorator, as the data has no ground there: x 683 to 768 and x 1203 to 1365 beside the harbour walls, x 0 to 257 in the west and x 1710 to 2048 in the east. The game map only shows a patch of water before the harbour.","applies_to":{"box":[0,1216,2048,1850]}},
{"id":"shops-without-names","for":["reviewer"],"text":"The game map prints no name for a shop, square or water here, only three shop icons, and no file in the sandbox has their names. So only the exits have labels.","applies_to":{"box":[930,780,1015,1172]}},
{"id":"exit-arrows-at-the-bend","for":["reviewer"],"text":"The ways past the exits turn a corner. The arrows start at the bend and point the way the game map's arrows do, not along the short piece after the corner.","applies_to":{"box":[785,657,1135,1048]}},
{"id":"quay-ramp-and-pier","for":["reviewer"],"text":"The way down to the low quay and the slope of the pier have no lines across them in the texture. They are ramps and stay plain floor.","applies_to":{"box":[896,1126,1007,1254]}},
{"id":"gate-towers","for":["reviewer"],"text":"The six small blocks beside the three exits are the gate towers the game map draws. Each shares one side with the wall of the way on purpose.","applies_to":{"box":[847,719,1073,1059]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report of the decorator, map 53/0 (Nashmau), r0

There were no remarks and no findings.

## Drawn

- Water: the sea before the harbour, out to the edge of the map, with the cliffs, the rock in the east and the islets of the data.
- Landmarks: the three gold buildings, the two harbour towers and the six gate towers at the exits.
- Stairs: six flights. The way down to the low quay and the pier are ramps.
- Decorations: the ropes and sign gates beside the south building, three shop counters, the wooden roof in the north corner, crates on the low quay, and a cart in each square. The game map does not show the counters, roof, crates and carts.
- Labels: the three exits to Caedarva Mire.

## Unsure

- The coast right beside the harbour walls and near the edges of the map is my own line: the data has no ground there. The game map shows only a patch of water, so the bay is much larger here than there.
- The shops have no names: the game map shows icons only, and no file here names them.
- The exit arrows start at the bend of each road and follow the game map's direction. The drawn road goes on round the corner.
''')
