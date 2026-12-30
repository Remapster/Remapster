# Carpenters' Landing, map 2/1: cartographer

## Round r0, fourth run
- south-landing-bay: done. The bay north of the South Landing is closed. The landing's wall-26 crosses the neck at full strength from (1249,1234) to (1265,1246). It bends a little south-west there, along the end of the reached floor. The bay keeps its floor, and its own shore line wall-52 is pale (F-03). This settles F009.
- The regeneration ticket: all three of its spots on this map are now closed. (1025,1176) and (977,933) were closed in the last run, (1282,1209) in this one. Its fourth spot is on map 2.
- river-course and east-bank-strips: followed in an earlier run, and left as they were.

## Unchanged
- Everything else: the rest of the landings, the piers, knolls, the ledge, the tunnels, the exits, the river and its islands, and the four bays by the western landings.
- Left out as before: the barges, floating logs, log piles, and slopes over 15 yalms.

## The checks
- `svgq.py finish`: reach is OK, with the five closed bays named in the handoff as meant. The seven loose ends are the river's open ends and the ledge's end. The two doors belong to the barges. It lists 292 drops with no line beside walked floor; I did not go through them again in this run.
- I looked at the preview of the whole map beside the game map, and at the South Landing close up.

## Unsure
- The game map gives the bay north of the South Landing the landing's floor colour, so the pale lines differ from it on purpose.
- The data has a scrap of reached floor, about 3 by 6 px, behind the new wall at (1263,1238). It is cut off from the rest among the rocks, and I took it for no way in, as the tries in the game found none.
- The neck at H-9: no unseen wall crosses it. The line stands where the reached floor ends, among steep rock.
- Whether the islands and far banks are really out of reach; the data does not settle it. If people can walk there, they need floor again.
- North of y 608 the river follows this game map alone. It should be compared with map 2/2.
- The closed tunnel ends at (784,1044) and (724,1140). The game map seems to leave them open, but the data has no exit there.
