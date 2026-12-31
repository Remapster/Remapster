# Survey of 37/105 (Temenos), round r0

## Trims

- **halls**: the two halls, four side rooms, the ways south and the round platforms with their ramps in the two towers. Cut 2 yalm over the floor (at 3 the leaning walls hid its edge). The upper halves of six dark pylons are dropped: they hid the edge of the platforms.
- **shafts**: the open shaft under each platform, where the data has a ground plane (-84 west, -100 east).

## Cover

Passed: halls 99.5%, shafts 98.7%, all floor 98.0%, which is just at the limit.

It passes only with 20 `notfloor` boxes, on the corners of the two square ground planes. Those corners lie behind the drawn shaft wall, inside the masonry, with nothing drawn there. The target of shafts follows the shaft wall in boxes for the same reason. Another `notfloor` takes the tips of three pylons.

"Floor no picture shows" lists the ramps, the platform discs and the shaft planes. The data has floor there and the game draws none, so no trim can show it; `handoff.json` gives their places.

## Remarks and findings

None in this round.

## Unsure

- Whether people ever stand on the shaft's ground. For the east tower `brief.md` says out of reach and the cover says reached. I kept it in the count and advise a dark shaft, not floor.
- The sloping panels round the shafts count as floor in the data. They look like the feet of the walls.
- The four gates at the outer ends of the halls: I take them as closed, from the door model and the missing exits only.
- The tracer finds no walls round the towers, with any of the four settings tried.
