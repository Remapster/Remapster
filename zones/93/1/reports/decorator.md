# Decorator, map 93/1 Ruhotz Silvermines, r0

There were no remarks and no findings.

## Drawn
- The lift in the big chamber (G-8/G-9): a plain platform outline with its ramp, and the label "Elevator" with a leader (E-10). The label stands outside the chamber, so that it does not read as the chamber's name.

## Left out
- Water, exits, place names: the game map and the brief have none. The four passages get no label (E-04).
- Stairs: the height map and texture show slopes and two short plank ramps, no steps.
- The hoist platform, carts, sheds, scaffolds and loose rocks: the game map does not draw them.

## Unsure
- The game map does not show the lift either. If the map should keep strictly to the game map, take out `lift-platform` and the label `lift.elevator`.
- I could not tell whether the lift runs in play. The brief puts door _2l8 24 px away from its cage.
- The hoist is about as large as the lift. If editors want it as a landmark, it would be a second plain outline.

# r1

- F001, fixed: the lift's outline is now `rm-s-building` and its label is of type building, one style with 93/2. The label moved down 6 px to clear the grid line. I followed the finding's text for 93/2, as that map is not in this folder.
- The floorplan has three new ledges at the terraces of the big chamber. They touch nothing of mine.
