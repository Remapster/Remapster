# Xarcabard, map 1: cartographer, round 1

There were no notes and no findings to answer.

## What I drew
- One floor for the whole snowfield, taken from the edge of the walkable floor and simplified. Traced lines keep their ids where one of my lines follows them.
- Every cliff between the west field, the main field, the north ledge and the platform by the Uleguerand tunnel, with the two ramps open.
- Tunnels at full length. The ways on past the three exits are in `context`, with their side walls.
- Tunnel walls are moved apart by 1 to 3 px at the narrowest places, so the way does not close under the line width.
- The cliffs of the high ground and the mesas, as the game's map has them, without floor.

## Left out on purpose
- The model's square outer steps, the far mountains, the trim round the tunnels, and the cliff line north of the west field that the game's map also omits.
- Rocks, crystals, fallen logs and barricades: the floor runs on under them.
- The high ground the brief lists as "floor past exit z340 / z344". It is the tops of cliffs, not a road, so it is not in `context`.

## Unsure
- The crevasses. The game's map has none. I drew them because they are drops people walk round, the narrow ones as single lines.
- Whether the blind tunnels should look fainter than the open field.

## Tool trouble
- `xi crop` stops with FileNotFoundError on every `texture`, `walls` and `walkable` picture here: the texture map is in tiles, and `ximap.when()` asks for the date of `texturemap.field.webp`, which does not exist. I used `scratch/xi2.py`, which runs the same tool and only skips that date. The tool itself is unchanged.

# Round 2

- F001: the upper cliff south-west of the main field is one line again, with its bend at (848, 1100). wall-34 is joined into wall-33.
- F003: a short line for the step on the north ledge (wall-45). I had missed it in round 1.
- F004: the cliff goes on past the east tunnel's end (wall-46). I had left it out in round 1 because it looked like a spur of the tunnel.
- Nothing else in the drawing changed. brief.md only gained my own handoff notes.
- `scratch/draw.py` built round 1 only. The drawing has been edited by hand since.
