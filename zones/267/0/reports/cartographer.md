# Kamihr Drifts, map 267/0: cartographer, round r0

This run went on from the drawing of 2026-12-31. One line changed: the edge of the hollow in J-8.

## Remarks and findings

- **hollows-with-water**: done. The closed line `wall-64` round the hollow at (1279, 1034) no longer has `data-pit`, so compose leaves the brown fill out. The line keeps its place and size, and there is no floor inside. `wall-62` and `wall-63` stay pits. The handoff now asks the decorator to fill the hollow with `rm-f-pond` (`east-hollow-pond`), and takes back the older entries about a pit there.
- **snow-bank-closed** and **west-cave-closed**: done in an earlier run. I looked at both places again; they are as the remarks ask, and unchanged.
- There were no open findings.

## Checks

I looked at the preview of the hollow and of both older places up close, and of the whole map beside the game map at normal size.

- `reach`: OK, nothing but the five places that the handoff calls meant.
- `lint`: 8 loose ends, as before: six ends of the ice faces, two at the open west gate.
- `doors`: `_7f3` and `_7f4` are named, as before. I did not look into them again.
- `drops`: 184 beside walked floor have no line, as before, the tallest 9.5 yalms, at the ice spires. I did not go through them again.

## Unsure

- Until the decorator fills the hollow, it shows as bare paper in the preview.
- The pond closes the way between the east field and the way south of it from side to side. `stops.geojson` has an unseen wall along its south edge that stops people both ways, so I take that as right.
- The west gate at (790, 1036) is still open. The brief lists a way to Outer Ra'Kaznar there, set by hand and not exact, and the data has no floor past it. If the gate never opens, E-01 asks for a wall line.
- The way past z7f2 follows the rock only to about x 755. Its direction from there to x 733 is a guess.
- Between each ledge at the cave mouths and the first dash, 1 to 3 px of the way have no side line. It hardly shows at normal size.
