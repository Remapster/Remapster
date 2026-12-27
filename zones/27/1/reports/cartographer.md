# Cartographer, round r0, map 27/1

There was no feedback and there were no open findings.

## Drawn

- The whole map is laid stone, so all walls are built and straight. The vault's ribs, which break the traced lines every 32 px, are left out (W-07). The walls fit the game map without a shift.
- The tunnels and the small hall north-west of the round hall are not on the game map, but people walk them. They are drawn from the data, open to map 27/2 at (320, 512) and (704, 512).
- The round hall is a plain octagon, with the two low walls beside its south-east doorway. Its north-west doorway has its true width, with the 6 yalm ledge behind it.
- The channel in the southern tunnels has one thin line along each side (W-08), and plain floor runs over it.
- The gutter in the small hall, 2 yalm deep, is a pit (W-12).

## Left out or changed on purpose

- The stone beams, door lintels and the cornice over the gate: they are no floor.
- The low pipes past the ends of the channel and the gutter, and the gutter's two short ends behind the slabs.
- The small cave past the exit. The way is drawn straight and with solid sides, as on the game map, so its floor has `data-covered="no"`.
- The step round the round hall's floor, about 0.2 yalm.

## Checks

- `reach`: the exit is reachable and the ways to 27/2 are drawn. One walkway is reported as an island and marked as meant.
- `lint`: what it still lists are the free ends of the two blocks by the gate and the two short jambs of the north-west doorway. All are meant.
- `drops`: the five without a line are in the cave past the exit and at the gutter's short ends, both left out above.

## Unsure

- **Channel, dry or water.** The data flags water; the 3D view shows a dry stone bed and the game map shows no water. I drew it dry. For water, its bed must be cut out of the floor.
- **Climbing out of the channel.** It is about 1 yalm deep, right at the limit people can walk up. I took it as walkable.
- **Rope ladder.** I did not find proof that people can climb it, so the way from the round hall to the north-west rests on the picture.
- **Gutter as a pit.** The data flags water there too, and the pictures show none.
