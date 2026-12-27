# Report: 56/5, round r0

No remarks and no findings were open.

## Drawn
- One natural floor with its rim, from the walkable floor of the data, simplified. The flared ends of the data at the four passages are cut square.
- The arena's two high banks, the rope bridge, four pits, two solid rocks.
- Three rock pillars in each of the six pillar caves, and the ledge in each of the four round caves.
- Seven storage decks with their flights on the upper level.
- Four passages, open, each with 34 px of way beyond.

## On purpose
- The rim is drawn as four long lines, each joining many traced lines, so most lines have new ids. Only one kept a traced id. The traced lines themselves are covered, except short ones on wreckage, crates, low rocks and under the decks.
- The three other round caves use the ledge measured in the north-west one, turned: the caves have one shape (T-07).
- Not drawn: the gate frames, the barred stores under the decks, low rocks and hanging rock, wreckage in the pits.

## Unsure
- Whether the four passages should be open. The rules and the brief say so; the game map and the 3D view show rock.
- Whether the round caves can be walked in both directions. The slope beside the ledge is gentle in the data, against the surveyor's guess of a one-way drop. Heights along the slope agree in all four caves, but I cannot test the game's own collision.
- The deck edges are strong for such small decks; the game map draws none.

## Checks
- `reach`: all ways are joined.
- `lint` lists 12 loose ends: the open ends of the ledges at the steps and in the round caves, all meant.
- `doors` lists the three rock doors and the lid at (1024, 1024) as having no line. The rock doors are open tunnels as wide as the tunnel; the lid is on the bridge.
- `drops` still lists 119. The tallest were looked at (hanging rock, bridge posts, wreckage, slopes under the arena's edge in the other trim), not every one.
