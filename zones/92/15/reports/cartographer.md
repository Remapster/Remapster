# Cartographer, 92/15 Beadeaux [S], round r0

**draw-the-dome: done.** Qulun Dome at L-7 is drawn with its walls, in a group of its own. The tunnels at L-8 and M-8 run through the open doors _2k6 and _2k5 into it, and the two faded ends there are gone. Nothing else in the drawing changed.

- **Shape**: a rock hall with natural walls. The traced lines had gaps, so the north side and the west side are closed along the edge of the rock in the texture and height maps.
- **The shelf**: a rock shelf, 1 to 2 yalm high and up to about 10 px wide, runs round the north, west and east sides. The wall stands behind it and the shelf has no line of its own (W-05). The hall is therefore a little wider than the walkable floor.
- **Left out**: two short plank fences, three pillars and the stone platform at the north wall. They are in the handoff for the decorator.
- **No room outline**: people walk through the dome from door to door, so it is floor with walls.

**Not carried over from the original** (`floor-7`, `floor-9`): both are the ways past exits that are gone here, so they stay out.

**From the last run, unchanged**: the west tunnel ends with a wall at the gate at x 1088 (F001, refusal accepted). The handoff has the new row numbers of the brief's table.

Checks: `lint`, `reach` and `doors` are clean. `drops` lists nine short ones beside walked floor, up to 1.5 yalm. Three are in the dome: the foot of a pillar and the two steps of the platform. The other six are at the steam vents and statues and in the large chamber in K-7, in parts taken over from the original, and stay as approved.

Unsure of:

- Whether the two fences in the dome should be drawn. They are about 14 px long each, and people cannot walk through them.
- Whether people reach the west tunnels in the game. The brief counts their floor as out of reach, but the game map draws them and the brief lists two passages there.
- Whether the gate at x 1088 ever opens in the game. The data lists no door there, but it has a keyhole.
