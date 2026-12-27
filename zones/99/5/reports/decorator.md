# Decorator's report, 99/5, r0

There were no remarks and no findings for me. This run takes over what changed on the original, 151/5. I looked at the whole map again beside the game map, the texture and height maps and 3D, and changed one thing.

## Changed

- **Pool edge**: the edge still had a gap and a small spike at (1098, 996), left from the original's east bridge, which this zone does not have. It is now one unbroken line, `pool-edge`, on the cartographer's shore.

## Kept

- **Pool**: filled where the east bridge was; it runs on under the platform.
- **South stairway**: stair lines on its three legs, none on the landings. The height map shows it going down from 0 to -16 with level corners, and 3D shows steps.
- **East room**: one fire stand at (1248, 992). 3D shows it, and no braziers.
- **Palm**: the one palm that is in the decor now, see below.
- **Labels**: none. The game map prints no name in the drawn area, and the map has no exits.

## Unsure

- **Palms**: the last run had seven, this run's decor came with one. I take that for the change on master and left it. The texture map still shows all seven, so if it was not meant, the other six are to be put back.
- **Stairs in a covered way**: F-08 excludes only rooms and buildings, so I kept them.
- **Fire bowls on the platform**, at about (1038, 974) and (1074, 974): left out, as they would blur with the platform's edge and the island's dashes.
- **For compose**: F001 and F003 are not mine and I did not work on them. The dashed sides of the south stairway still stop without a fade.
