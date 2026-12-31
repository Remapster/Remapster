# Yahse Hunting Grounds, map 260/0, round r0

This run is for a regeneration ticket. `drawing.svg` is unchanged.

## Remarks and findings

- **islet-line-full** (Bev): followed. The islet's line, `wall-29`, stays at full strength, without `data-unreached`.
- **F002**: refused, as it asks for the opposite of that remark, which ranks higher. It rested on my handoff entry `islet`, which said that nobody reaches the islet. That entry is corrected.
- **The ticket's reasons**, the woods and the nation's banner, are the decorator's. They ask nothing of the walls and floors.

## What is drawn

- **Paths and clearings**: one floor, natural ground, with a natural wall along the rock step beside it. The course is that of the game map, the shapes and positions are the data's.
- **Three beaches** in the east, down to the shore at -4 yalms.
- **Coast** of the Senroh Sea with its two headlands, and the islet in the middle bay.
- **Exits**: three to Ceizak Battlegrounds in the south, drawn on to the end of the data, and two to Moh Gates as covered cave tunnels.

## How the walls were made

The traced lines follow the step beside the path only in pieces. I drew the walls by a script (`scratch/draw.py`) along the height at that step, moved them 0.7 px out so that tight bends stay open, and looked at every region over the texture. The shores and coast are drawn by hand.

## Left out on purpose

- The grass above the paths. The game map does not show it as a way.
- The second, higher rock step, and the false lines round trees and fallen trunks.
- The top of the fallen tree that the brief lists as level 1.
- Four small rocks, which would be blots at this scale.

## Unsure

- **The islet.** That players get there by watercraft rests on the remark, which cites players' guides, and on the marker on the beach across from it. Nobody has tried it. The data has no walkable floor on the islet, so it is drawn without floor; an editor should say whether it needs some.
- **The grass above the paths.** The data lets people climb it at some 20 short spots where the step is under 1 yalm, and a few gathering points stand on the bank. Somebody who knows the zone should say whether players get up there.
- **The coast past the data**, north of (1516, 832) and south of (1484, 1248), rests on the game map alone, which may sit some px off.
- **The shore of the middle and south bay** is about 15 px farther west than the beach the game map paints.

## Checks

`reach`: all 5 exits reachable. `lint`: two loose ends, the open ends of the coast, meant. `doors`: five open; six report no line, as they stand free in the middle of a path or beach. `drops`: many on the grass that is left out.
