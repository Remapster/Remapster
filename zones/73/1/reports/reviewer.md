# Review r0 of 73/1, Zhayolm Remnants, after the zone review

F001 (teleporter platforms) and F002 (width of the stairs) are fixed. No new findings. All 18 cells were looked at again; only the platforms and the stairs changed.

What the checks still print, and why it is fine:

- **lint, 8 loose ends**: the two sides of the doorway of each teleporter hall. The openings are real.
- **doors, 5 with "no line"**: all five openings are there, 9.6 px between the line ends for a door of 6.4 px. The door stands in the thick wall, a little off the drawn line.
- **drops, 68**: those of 1.4 yalm are column bases and trim, those of 6 yalm door frames beside a drawn wall. None is a ledge.

For the editors, where I am unsure:

- **Teleporter platforms**: the game map does not draw them. They are in the texture and now have the form F001 asks for. I see only this map, so I could not compare them, or the stairs, with maps 73/2, 73/3 and 73/6 myself.
- **Height tone**: the halls lie between about 8 and 20 yalm, yet all have the same tone; only the low south corridor is darker. This comes from mapgen's minimum range of 120 yalm (`mg tone`), and the style guide says a map with little height hardly changes colour. The stairs show the climbs, but not which way they go up.
- **South end**: the marker `assault_seal` lies just past the closed end. The data has no exit or floor there and the game map closes it, so the wall is right by what we have.
