# Decorator, map 176/5, round r0 (regeneration ticket)

## Remarks

- **drop-to-map-4-arrow** (Bev): done. The new arrow `oneway.to-map-4` stands at the north mouth of the southwest tunnel, tail at (768, 1142), head at (761, 1097), pointing north and a little west. It has 0.9 of the stencil's size, which the two points give, and leaves about 7 px free on each side of its head. No ledge is drawn there. The 3D view shows the ground falling away to the north, beyond the mouth. I did not measure the fall or test the way back.

Nothing else in the decor changed. No findings were open.

## What is there

- **One-way arrows**: `oneway.to-map-4`, and `oneway.tunnel` for the four steps on the way down to the south cavern (F002, settled earlier). The old handoff described `oneway.tunnel` as mirrored and crossing two ledges. It is drawn unmirrored and crosses `ledge-4` only. I corrected the text, not the arrow.
- **Names and landmarks**: none. The game map shows only the cave's outline, the title and the compass. mapgen adds the last two.
- **Exits**: the brief lists none to another zone. The two passages get no label (E-04).
- **Water**: the data has pools and puddles, the game map plain ground. By S-01 they are left out.
- **Stairs**: none. The four ledges are single rock steps without treads.

## Unsure

- The tip of the new arrow lies about 11 px past the end of the drawn floor, where the way has faded out. The remark's points put it there. At 0.65 of its size it would lie wholly on the way, but then it would not reach both points.
- `stops.geojson` marks a way back (`way_back`) for the drops in the tunnel to the south cavern. By E-09 a drop in a tunnel keeps its arrow all the same.
- Whether the editors want the pools after all. The cartographer would have to cut them out of the floor first.
