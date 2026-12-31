# Review r0 of map 184/15, regeneration ticket #823

The three new remarks are followed, F003 and F005 are fixed, and there is no new finding. All 26 cells were looked at.

- **West door (J-8):** two jambs at x 1216 with an opening from y 1015 to 1033. Behind it only the start of the way, which fades out.
- **Exit to Upper Delkfutt's Tower:** the arrow runs west from x 1168 to 1116, with the name in three lines left of its head.
- **Corridor and spiral stairs (I-8, H-8):** no floor, wall, ledge, dash or tread is left.
- **The gate _543 (I-6):** still closed, with nothing behind it.

## Routes

- Upper Delkfutt's Tower (I-8) to the great hall: by J-8. The doorway reads as a way out, and the arrow says where it goes.
- Great hall to 184/1: by J-9, J-10, I-10, H-10, H-9, the round hall at G-9, F-9 and F-8. Open all the way; it fades out at the passage.
- Great hall to the three cells: by L-7 to M-7, by L-8 to M-8, by K-9 to L-9. Each door is an opening.
- Great hall to the north corridor: by the stairs at K-7 and K-6. East by L-6 to the round hall at L-5/M-5, a dead end with a clear shape.
- North corridor west: by J-6 to I-6. It ends at a wall without a name; that is the gate _543, closed as the older remarks ask.

## Unsure

- **The exit itself.** The data has no zone line at the west door, and its collision is shut there. I went by the remark, which says Akaden confirmed the exit.
- **The name's height.** It is centred at y 1016, where the remark says about 1008. At 1008 the grid line y 960 would run against the first line, so I count it as followed.
- **The passage to 184/1 at (1024, 703).** It is left out here on purpose. Whether 184/1 closes its side too cannot be seen from this folder. The same goes for the other side of the west door on the map of zone 158.

## What the checks flag and why it is fine

- `labels`: the grid line y 960 through the exit name. Only the text box reaches it; at zoom 5 the letters stand clear below it.
- `doors`: _543 is narrow because wall-19 closes it on purpose.
- `lint`: the eight stubs are the jambs of the three cell doors and the west door.
- `reach`: the passage at (1024, 703) is meant, by the handoff passage-1024-703.
- `drops`: 29 of the 30 with no line lie behind the west door or the gate, where nothing is drawn. The last, at (1252, 1260), is 1 yalm long and 1.1 high, on the edge of the bend at J-10. The 13 with a line just off lie along drawn walls; I judged them by position and the handoffs, not in 3D.
