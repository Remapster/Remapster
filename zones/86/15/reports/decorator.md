# Decorator report, map 86/15, round r0 (ticket of 2026-12-31)

## The remark `ticket-2026-12-31`: carried out, all six places

The brief's table "Hollows with water" has a deep hollow (terrain 9) at each of the six places, so the condition holds. None is shallow only. The 3D view and the game map still show no water there; by W-12 the floor data decides.

| place | pond | where |
|---|---|---|
| (992, 976) | `pond-cavern-north` | big cavern, people walk round it |
| (1012, 1000) | `pond-cavern-south` | big cavern, people walk round it |
| (1000, 856) | `pond-north-tunnel` | across the tunnel to 86/9 |
| (940, 1128) | `pond-southwest-tunnel` | across the tunnel to the south-west part |
| (1304, 936) | `pond-east-tunnel` | across the tunnel to 86/11 |
| (1320, 980) | `pond-far-east-tunnel` | the same tunnel, nearer the passage |

- Each has the pond colour, `rm-f-pond`, and fills the gap the cartographer left in the floor, point for point.
- Each shore has the thin, light edge of the three side caves. In the tunnels only the two shores across the way have it, so the way over the water stays open, with no wall.

## Unchanged

The three ponds in the side caves, the six flights of stairs and the empty `labels.json`.

## Unsure

- The table also lists deep water at (928, 1113), (1014, 845) and (1332, 969). These points lie in the small burrows beside three of the tunnel ponds. The floorplan and the game map leave those burrows out, so no water is drawn there.
- Whether the rock steps should show as stairs. They are natural, but they do run across the climb.
