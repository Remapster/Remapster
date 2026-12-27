import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map shows the whole cave as the game map has it: three heights, five closed dead ends and six ponds, "
 "with every way open and every wall joined. No fault in the drawing found. One question on the data: two dead ends hold a crystal that may be a way out.")
d['coverage']['G-6']="north dead end closed all round, its neck open to the hall, walls join; a crystal stands in it, see the finding at G-10"
d['coverage']['G-10']="dead end near (864,1308) closed, rock all round it in 3D, so the wall is right; the crystal in it and the marker zone_to are raised for data; other walls whole"
d['new']=[{"role":"data","cell":"G-10/a3","box":[842,1290,885,1328],"ids":[],"severity":"low","category":"missing",
"title":"A possible way out at the crystal in the south-west dead end is not in the exits",
"text":"A small group of crystals stands on the floor at (858,1309). The marker zone_to, with target zone 276 in features.geojson, is 9 px from it at (866,1314), but exits.json is empty and the brief lists no exit. "
"A similar group stands in the north dead end at (925,727), cell G-6; the other three dead ends have none in the texture. Behind both the 3D view shows unbroken rock, so if they lead anywhere it is by the crystal and not through the wall. "
"Please check in the game whether they are ways out and where they lead. If so, enter them in the data with their targets. The walls there are right as drawn: keep them closed, also if the exit is confirmed, unless a real opening is found."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 272/2 (Dho Gates)

All 21 cells were looked at, on the map and beside the height map, the texture and the game map. The drawing has no fault that I found. One low finding goes to `data`.

## Unsure

- **Two possible ways out.** A small group of crystals stands in the south-west dead end at (858,1309) and a similar one in the north dead end at (925,727). The marker `zone_to` (target zone 276) is beside the first. Nothing in the files says what the crystals do. The rock behind both is unbroken in the 3D view, so I would not open a wall there, though two handoffs suggest it if the exit is confirmed.
- **The three heights hardly differ in tone.** The north halls are near 20 yalm, the middle ones near 10, the south ones near 0. mapgen's own setting gives this range little more than one step of tone. H-01 says a map with little height hardly changes colour, so I raised nothing. An editor who wants the three floors to stand apart can ask the cartographer to set the three heights.

## Checks

- lint, doors, labels, leaders and decor-check are clean. Reach lists the cave as one island, because the data has no exit; the floor is all joined.
- The drops check lists rock steps of up to about 3.6 yalm at the foot of the walls and the rock over the pond mouths. I looked at these areas in the cell pictures and the height map, not at each listed step, and agree with the cartographer that they need no line.
""")
