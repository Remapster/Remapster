# Kamihr Drifts, map 267/0: cartographer, round r0

This run went on from the drawing of 2026-12-27. Only the three places below changed.

## Remarks and findings

- **west-cave-closed**: done. A natural wall from (741, 1384) to (742, 1391) closes the west arm. The cave behind it is gone, floor and both sides, and so are the last 3 px of the arm west of the wall.
- **snow-bank-closed**: done. Natural walls close both feet of the bank, at x 1194 and x 1238. The two side walls are split there, and the pieces between have `data-unreached="1"`. The floor is unchanged.
- **F002**: fixed. The way past the passage z7f2 goes on to x 733, and its dashed sides fade out in the preview.

## Checks

I looked at the preview of the whole map, and closely at the three places.

- `reach`: both exits are reachable. It names two islands, the snow bank and the field behind the ice. Both are meant, and the handoff says so.
- `lint`: 8 loose ends, none at the places changed. Six are ends of the ice faces, two are the open west gate.
- `doors`: `_7f3` and `_7f4` are named, as in the last run. I did not change anything there.
- `drops`: 184 beside walked floor have no line, the tallest 9.5 yalms, at the ice spires. I did not go through them again.

## Unsure

- The west gate at (790, 1036) is still open. The brief lists a way to Outer Ra'Kaznar there, set by hand and not exact, and the data has no floor past it. If the gate never opens, E-01 asks for a wall line.
- Whether the hollow south of the east field is a pool or a dry pit.
- The way past z7f2 follows the rock only to about x 755. Its direction from there to x 733 is my guess.
