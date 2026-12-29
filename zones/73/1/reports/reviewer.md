# Review r0 of 73/1, Zhayolm Remnants

No findings. All 18 cells were compared with the texture, the height map and the game map.

What the checks still print, and why it is fine:

- **lint, 8 loose ends**: the two sides of the doorway of each teleporter hall. The openings are real.
- **doors, 5 with "no line"**: all five openings are there, 9.6 px between the line ends for a door of 6.4 px. The door stands in the thick wall, a little off the drawn line.
- **drops, 68**: those of 1.4 yalm are column bases and trim, those of 6 yalm door frames beside a drawn wall. None is a ledge.

For the editors, where I am unsure:

- **Rings in the teleporter halls** (`teleporter-a` to `teleporter-d`): the game map does not draw them. They are the round plates in the texture and tell these halls from the others, so I left them. Whether they stay is a matter of taste.
- **Height tone**: the halls lie between about 8 and 20 yalm, yet all have the same tone; only the low south corridor is darker. This comes from mapgen's minimum range of 120 yalm (`mg tone`), and the style guide says a map with little height hardly changes colour. The stairs show the climbs, but not which way they go up.
- **South end**: the marker `assault_seal` lies just past the closed end. The data has no exit or floor there and the game map closes it, so the wall is right by what we have.
