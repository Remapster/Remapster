# Lebros Cavern, map 63/9, rounds r0 and r1

## Round r1
- F003: the five small lava pools are drawn as closed lines, the floor cut out inside. The decorator adds the lava.
- F005: the two south-east pools no longer have the pit mark.
- F002 and F007: all six passages have solid sides.
- Unsure: people can walk over the five small pools, and the game map shows plain floor there. They are drawn as holes with lava for one look in the zone.

The rest below is from r0, corrected where r1 changed it.

## Drawn
- All tunnels and chambers as natural ground with natural walls, from the traced lines, with small nooks left out.
- The chasm: two ledges, four bridges and the ramp as floor, and the lava between them as six pits.
- The two pools of the south-east chamber and the five small pools as lava pools, without a pit mark.
- The six passages to maps 63/4, 63/5 and 63/8, open, with a short way past each.

## Moved or left out on purpose
- The ledges are up to 2 px wider on the lava side than in the data, so that their floor can be seen.
- False traced lines at the lava squares, the arms of the south-east chamber, and shelves nobody reaches.
- Bridges and ledges are on floor-L0: nothing walked lies under them.

## Checks
- `svgq lint` and `svgq reach`: nothing found.
- `svgq doors`: ten doors reported. They stand in narrows of the rock, narrower than the door box, and are open.
- `measure drops`: 25 without a line beside walked floor, the tallest 3.3 yalm. By their positions they are edges of the data at passages and short uneven spots along the tunnel walls. I did not look at each in 3D.

## Unsure
- The chasm as pits: the game map shows it as open floor, so it looks quite different.
- The way past the passages is a straight piece of 36 px. The next maps may bend sooner.
