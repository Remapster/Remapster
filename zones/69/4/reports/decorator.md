# Decorator, map 69/4, round r0

A run for a regeneration ticket about the south dead end in G-12. There are no findings for this role, and one remark. `decor.svg`, `labels.json` and `handoff.json` are unchanged from the last run.

- **The ticket (G-12):** the cartographer's drawing already has the blunt end, and the preview shows it. No decor lies near it, so nothing of this role had to change.
- **drop-behind-passage-h4:** done in the last run and looked at again. The small red one-way arrow (E-09) lies in the west passage of H-4 at (1010, 545) and points west along the way. It is 0.4 of full size, and about 2 px of floor stay free on both sides.
- **The other arrows and stairs:** the arrows on ledge-1 and ledge-2 point the way `stops.geojson` gives for these drops (east and north), which are the only two places with drops in it. The stair lines still meet the walls in all five bends.
- **No water, landmarks or names,** as the game map shows none.
- **Checks:** `decor-check`, `labels` and `leaders` report nothing.

## Unsure of

- That the drop in H-4 works one way is judged from the heights and the picture (last run), not tried in the game.
- The passage at (764, 1441) in F-11 has no arrow: the 3D view shows low rock steps going up to the west, which look walkable both ways. Their heights were not measured.
- The five bends are natural rock steps, and the cartographer read them as sloping rock. Taking the lines out again means removing the shapes `stair-*`.
