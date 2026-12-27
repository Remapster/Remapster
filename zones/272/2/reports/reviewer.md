# Review r0, map 272/2 (Dho Gates)

All 21 cells were looked at, on the map and beside the height map, the texture and the game map. The drawing has no fault that I found. One low finding goes to `data`.

## Unsure

- **Two possible ways out.** A small group of crystals stands in the south-west dead end at (858,1309) and a similar one in the north dead end at (925,727). The marker `zone_to` (target zone 276) is beside the first. Nothing in the files says what the crystals do. The rock behind both is unbroken in the 3D view, so I would not open a wall there, though two handoffs suggest it if the exit is confirmed.
- **The three heights hardly differ in tone.** The north halls are near 20 yalm, the middle ones near 10, the south ones near 0. mapgen's own setting gives this range little more than one step of tone. H-01 says a map with little height hardly changes colour, so I raised nothing. An editor who wants the three floors to stand apart can ask the cartographer to set the three heights.

## Checks

- lint, doors, labels, leaders and decor-check are clean. Reach lists the cave as one island, because the data has no exit; the floor is all joined.
- The drops check lists rock steps of up to about 3.6 yalm at the foot of the walls and the rock over the pond mouths. I looked at these areas in the cell pictures and the height map, not at each listed step, and agree with the cartographer that they need no line.
