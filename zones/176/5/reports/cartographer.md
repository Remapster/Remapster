# Report, map 176/5, round r0 (regeneration ticket of 2026-12-31)

## Remarks
- ticket-2026-12-31, done for the cartographer's part: the three pools are cut out of the floor, about 2560 square yalms in all. They are the west half of the north cavern, the bend at H-7/H-8, and the west half of the south cavern with the tunnel to 176/4. The edges follow walkable.geojson, with the corners softened. Every shore is the lighter line; no wall crosses a way.
- The pond fill and the smaller red arrow at H-9 are the decorator's.

## Drawn
- Banks of dry ground along the walls stay floor, each with its shore line.
- The shelf in the bend of the southwest tunnel keeps its two ledges; they are the water's edge there.
- Walls, tunnel ledges and door _4w9 are as before. Five walls got a point where a shore meets them, which moves them by less than half a px.

## Moved or left out on purpose
- Six puddles under 50 square yalms stay floor. The two largest have about 47.
- Scraps of dry ground inside the pools, the largest about 5 square yalms, and a few thin strips at the walls are drawn as water.
- The holes high in the rock and the two roped-off hollows stay closed off by the wall.

## Checked
- I looked at the preview with a test fill of water, since removed. The ways read as open.
- `svgq finish`: the door is open. It lists the floor pieces between the pools as islands; the handoff says they are meant. It still lists one gap of 6 px, which is the narrow bank at (783, 1152), and five short drops of up to 1.4 yalm, which I left as they are.

## Unsure
- The passage to 176/4: the water ends in a straight light line at the map's edge, and the short way beyond is plain floor, though in the 3D view the pool bed goes on. compose has no way I found to let water go on there.
- The four tunnel ledges at H-9: whether people can get back up. stops.geojson marks a way back for these drops; I did not look into it, as it is not part of this ticket.
