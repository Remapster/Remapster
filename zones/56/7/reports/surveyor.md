# Surveyor's report, map 56/7 (Periqia), r0

## The trims

| trim | shows | cover |
|---|---|---|
| `caves` | the whole map with the rope bridge and the two timber lofts | 98.8% |
| `under` | the same map without bridge and lofts, for the floor under them | 99.5% |

All floor together: 99.4%. The cover passes, and "Floor no picture shows" is empty.

- One `cut` in each trim takes the cave ceilings and overhanging cliffs away.
- A `keep` in `caves` holds the planks of the bridge. The cut took its middle, where the data has no floor.
- Six `notfloor` take out rock tops, two cliff ledges 15 yalm over the tunnels and the lintel of a gate, 58 square map units in all. I judged from heights and 3D views that nobody gets up there.
- The boulders in the caves stay. They hide a little floor, which is most of what `caves` misses besides the floor under the cliff edges.

## Wall lines

I kept the default settings. The edges of the upper ledges in the west cave are mostly missing. I tried `reach_yalm` 5, `cliff_run_yalm` 2.5, `gap_yalm` 8 with `shortest_line_yalm` 6, and `city_deepest_line_yalm` 16: none brings them. See `west-ledges` in the handoff.

## Remarks and findings

There were none.

## Unsure

- The north loft of the store cave: no stairs lead to it, so people may not reach it. The south storeroom is behind a shut gate. Both count as floor.
- The rock mass between ravine and west cave: its lower shelf at (201, 291), 16 yalm high, is marked as no floor too.
- The game map draws a wall between the store cave and the tunnel, where the data has a gate with an open way.
