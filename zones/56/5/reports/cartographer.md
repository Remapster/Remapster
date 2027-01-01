# Report: 56/5, round r0 of the run of 2026-12-31

## This round
- ticket-2026-12-31, both parts done; it asks the same as F003 and F004.
- F003, fixed: the rock in the north-east cave (`ledge-12`) and in the south-west cave (`ledge-20`) is drawn again after the height map. The notch is now on the low side of the ledge, and no part of the rock is left outside.
- F004, fixed: the four rocks at the cave ledges are cut out of `floor-1` and show bare paper, with no hole or pit mark. `ledge-7` and `ledge-15` were checked against the heights and did not change.
- The handoffs cave-rock-nw, -ne, -se and -sw are gone: with no floor inside, the rocks are no islands any more. What they said is in cave-ledges.
- Nothing else in the drawing changed.

## Drawn
- One natural floor with its rim, from the walkable floor of the data, simplified. The flared ends of the data at the four passages are cut square.
- The arena's two high banks, the rope bridge, four pits, two solid rocks.
- Three rock pillars in each of the six pillar caves, and the ledge in each of the four round caves.
- Seven storage decks on the upper level, five of them with a flight of steps.
- Four passages, open, each with 34 px of way beyond.

## On purpose
- The rim is drawn as four long lines, each joining many traced lines, so most lines have new ids. Only one kept a traced id. The traced lines themselves are covered, except short ones on wreckage, crates, low rocks and under the decks.
- The ledge in the south-east round cave is the one measured in the north-west, turned by half. The ledges in the north-east and south-west follow their own heights.
- Not drawn: the gate frames, the barred stores under the decks, low rocks and hanging rock, wreckage in the pits.

## Unsure
- How people get onto the two decks without steps. The data shows no way up.
- Whether the four passages should be open. The rules and the brief say so; the game map and the 3D view show rock.
- Whether the round caves can be walked in both directions. The slope beside the ledge is gentle in the data, against the surveyor's guess of a one-way drop. Heights along the slope agree in all four caves, but I cannot test the game's own collision.
- The shadow at the foot of the cave ledges (F005, for compose) is still hardly to be seen in the preview. I left it to compose.
- The deck edges are strong for such small decks; the game map draws none.

## Checks
- `reach`: all ways are joined. It finds no islands.
- `lint` lists 4 loose ends, all at the open sides of deck steps, all meant.
- `doors` lists the three rock doors and the lid at (1024, 1024) as having no line. The rock doors are open tunnels as wide as the tunnel; the lid is on the bridge.
- `drops` lists 63, the tallest 3.5 yalm. None was looked at again this round, as no finding or remark is about them.
