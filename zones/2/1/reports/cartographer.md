# Carpenters' Landing, map 2/1: cartographer

## Round r0, third run
- F008: done. The four bays at H-7, H-8, G-9 and H-9 are closed at their necks by the landing's wall. They keep their floor, and their own lines are pale, as ground nobody can reach (F-03).
- F007: done. The river's shore and the landing meet at I-9 in one plain corner; the tiny loop is gone.
- The regeneration ticket names three spots on this map. (1025,1176) and (977,933) are closed with F008. (1282,1209) is not: see below. Its fourth spot is on map 2.
- river-course and east-bank-strips: followed in the last run, and left as they were.

## For an editor
- F009, the bay at J-9 (1282,1209): still drawn open. The data has it out of reach, but the game map gives it the same floor colour as the landing. Where the two disagree, F-03 leaves it to an editor. If it is closed, it gets the same treatment as the other four.

## Unchanged
- Everything else: the landings, piers, knolls, the ledge, the tunnels, the exits, the river and its islands.
- Left out as before: the barges, floating logs, log piles, and slopes over 15 yalms.

## The checks
- `svgq.py finish` still lists points. The loose ends are the river's open ends and the ledge's end. The two doors belong to the barges. The four closed bays are named in the handoff as meant. It lists 294 drops with no line beside walked floor; I did not go through them again in this run.
- I looked at the preview of the whole map before the change, and after it at the western landings and the north part of the South Landing.

## Unsure
- The neck at H-9: no unseen wall crosses it. The line stands where the reached floor ends, among steep rock.
- Whether the islands and far banks are really out of reach; the data does not settle it. If people can walk there, they need floor again.
- North of y 608 the river follows this game map alone. It should be compared with map 2/2.
- The closed tunnel ends at (784,1044) and (724,1140). The game map seems to leave them open, but the data has no exit there.
