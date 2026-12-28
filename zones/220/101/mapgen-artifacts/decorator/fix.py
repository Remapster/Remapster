p='scratch/build.py';t=open(p).read()
a=t.index("shape('engine','engine.pipes'");b=t.index('\n',a)
t=t[:a]+"shape('engine','engine.pipes','M976,1641 H1015 V1651 H976 Z M976,1662 H1015 V1672 H976 Z M1035,1641 H1074 V1651 H1035 Z M1035,1662 H1074 V1672 H1035 Z',x=U)"+t[b:]
t=t.replace('(1205,1156)','(1203,1156)')
open(p,'w').write(t)
import json
json.dump([
{"id":"no-water","for":["reviewer"],"text":"No water is drawn round the ship, as the remark no-sea asks. This is meant.","applies_to":{"box":[64,64,1984,1984]}},
{"id":"no-labels","for":["reviewer"],"text":"The map has no labels: there is no game map, exits.json is empty, and no file here gives a name for a place on this deck. Passages to the Main Deck get no name (E-04).","applies_to":{"box":[800,720,1224,1710]}},
{"id":"crates-and-racks","for":["reviewer"],"text":"Crates and barrel racks stand on the hold's floor in the paper colour, because nobody walks there. The barrels stand under the racks' top boards, so the texture map does not show them; mg view does. Their number is simplified.","applies_to":{"box":[830,875,1220,1172]}},
{"id":"stair-lines","for":["reviewer"],"text":"Each flight has 6 steps in the height map, about 12 px deep. The lines are 5 px apart as F-08 asks, so there are more lines than steps.","applies_to":{"box":[902,1560,1147,1630]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 220/101, round r0

## Remarks
- `no-sea`: done. No sea, waves or shore are drawn; the paper outside the ship is plain.

## Drawn
- Hold: the crates, two barrel racks and the feet of the two masts.
- Aft cabins: the two shop counters, two posts and the two flights of stairs to the Main Deck.
- Engine space: the shaft, the pipes and the ropes that close it. The shaft and pipes are paler, as nobody gets there.

## Unsure
- No labels: no file here gives a name for a place on this deck. If the editors want names such as a hold or a shop, they must give the text.
- The barrels are simplified: 6 in the north rack, 7 in the south one. The south rack also holds sacks or jars, which are not told apart.
- The stairs have more lines than steps, because the guide asks for lines 4 to 6 px apart.
- Left out as too small: a barrel with fishing rods beside each counter, and the goods hanging in the shop.
""")
