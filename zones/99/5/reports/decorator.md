# Decorator's report, 99/5, r0

One remark, no findings. I added what the remark asks for and left all other decor as it was. I looked at the whole map again beside the game map.

## Remarks

- **deck-spur-arrows** (Bev): done. A small red one-way arrow stands across the end line of each spur of the round platform: north at (1056, 953), south at (1056, 1031), east at (1094, 992). All point outwards, at size K 0.3, with the tail on the spur and the head past the end line. The end lines stay, and the bridge to the west gallery has none. `stops.geojson` agrees: a drop of 21 yalms at each of the three, with no way back.

## Kept

- **Pool and its edge, stair lines, fire stand, palm**: unchanged.
- **Labels**: none. The game map prints no name in the drawn area, and the map has no exits to other zones.

## Unsure

- **South and east arrows**: their heads cross the pool's edge, as the shore lies only a few px past those spurs. At K 0.3, the smallest size allowed, this cannot be avoided at the given spots. They still read clearly.
- **Palms**: the decor has one, the texture map shows seven. The one came from master and the last review accepted it, so I left it.
- **Stairs in a covered way**: F-08 excludes only rooms and buildings, so they stay.
- **For compose**: F003, F004 and F005 are still open and not mine.
