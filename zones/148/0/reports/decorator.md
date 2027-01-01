# Decorator, 148/0 Qulun Dome, r0

No remarks and no findings to answer.

## Drawn
- **Pond** in the north-east hall, in the pond colour, from the north to the south wall, with a thin edge on both banks and three small rocks.
- **Bone** across the west hall: two paper-filled halves on the cartographer's walls, the gap left open, with five of the larger splinters round it.
- **Crystal** (one stencil) where the walkable data has its hole in the west hall.
- **Idol** on its round base in the east chamber.
- **Exits**: "Beadeaux" in the west, and one "Beadeaux" with two arrows for z440 and z442.

No stairs: the south tunnel climbs, but the texture shows no steps, so it is a ramp.
The game map prints no names but the title, so there are no other labels.

## Unsure
- The arrow of z442 is a label with an empty text. The preview draws it well; I do not know whether the finished map treats it as a second link.
- The pond is brown in the game. It has the pond colour by S-03, though the game map draws no water there.
- The black patch in the west hall is left out. An editor may want it.
- The splinters are slightly larger and simpler than in the game, so that they can be seen. Wooden stakes and frames are left out.

# Round r1

- **F002**, partly: two red arrows across the new ledges, at 40 % of the stencil's size, as the full size hid the walls of these narrow tunnels.
- **F003**, fixed: the pond's edge follows the floor's points, even in width, and ends inside the walls.
- **F004**, fixed: the idol's ring is smaller and stands free of the wall.

Unsure: whether people can climb the two ledges at their sides. If they can, the arrows are wrong. Whether a stencil may be this small is for the editors.

# Regeneration ticket, 2026-12-31, r0

- **F006**, fixed: both red arrows are at size 0.3 and their heads stand in the middle of the floor, clear of the walls.
- **F007**, fixed: exit z440, where people only arrive, has no brown arrow and no name any more, but a small red arrow pointing into the map. "Beadeaux" with its brown arrow stands below the south tunnel, at exit z442. This also replaces the two arrows with one shared name from the first run.

Unsure:
- In the south and east tunnels about 1.5 px stay free beside the heads, not quite 2: the floor is about 9 px wide, the head 6.3 px, and 0.3 is the smallest size allowed.
- The label at z442 has the id of z440, because compose's list of exits has one label for both under that id. Without it compose draws a second "Beadeaux" at z440.
- Still not proven: that nobody can climb the two ledges at their sides.
