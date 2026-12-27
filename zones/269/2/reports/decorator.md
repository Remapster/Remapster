# Decorator, map 269/2 (Moh Gates), r1

## Findings

- F002, fixed: the cartographer now draws the three lava pools as pits, as on 269/1. My six lava shapes (fill and edge of each pool) are out. Nothing else changed.

## State of the decor

- `decor.svg` has no shapes: the lava pools were the only landmarks on the game map.
- No labels: the game map prints none but the title, and the brief lists no exits.
- No stairs: the four slopes between the three heights are bare rock, so ramps.
- No water on this map. The squiggles in the walls of the game map are vent shafts high in the rock.

## Unsure

- The walkable data has floor in the three pools. If people do walk on the lava, a pit would not fit, here or on 269/1. The cartographer says the same in the answer to F001.
- The marker data has points for zones 265 and 276 in two of the closed chambers. If these are ways out that should have a name, the exits are missing from the data.
