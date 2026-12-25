# Dynamis - Valkurm, 39/0, round r0

There were no remarks and no findings. I changed only the places in the brief's table and one the table lacks. The rest is the original's drawing.

## What changed

| place | what I did |
|---|---|
| K-5, gone exit | The floor goes on round the bend to the end of the walkable floor (y 640). A wall closes it. |
| L-11, gone exit | The floor goes on to the end of the walkable floor (x 1632). A wall closes it. |
| B-8, gone exit | The tunnel follows the data to the rock face where it ends. Its dashed line closes it. |
| G-9, gone exit | A palisade with a shut gate crosses the way, so I drew it as a built wall. The way behind it stays, with paler lines. The brief's table does not list the palisade. |
| L-6 and M-10, new boats | Nothing is drawn. The floor runs on under them, and the handoff suggests landmarks. |

## What I am unsure of

- **The boats.** They lie nearly from wall to wall, each time before a gone exit. The height map shows a gap to walk through, and the walkable floor runs on past them. But that floor also runs through the palisade, so it does not prove the way is open. If the boats do block the way in the game, K-5 and L-11 should get what G-9 has: a closed line at the boats, and paler lines behind it.
- **The gate in G-9.** It is shut in the 3D view. I could not check in the game whether it opens.
- **The palisade and the original.** I cannot see the original's geometry here, so I do not know whether the palisade stands there too.
- **The walls at the ends of K-5 and L-11.** They stand where the data stops, not at a cliff.

## Checks

I looked at the preview of the whole map before the changes, and of each changed place after them. `svgq.py finish` still lists the 11 open line ends and the undrawn drops. All 11 ends are on lines I did not change; I left those and the drops as they are, because the original is approved. `reach` names two islands, the whole map (it has no exits) and the way behind the palisade. The handoff marks both as meant.
