# Review r0 of map 64/0, Navukgo Execution Chamber

No findings. All 18 cells were looked at, against the heights, the texture and the walkable floor. There is no game map to compare with.

## Routes

- North exit to the north chamber: G-5, G-6, H-6, H-7. Open all the way; the mouth between the two small lava pools is narrow in the data too.
- North chamber to the south chamber: G-7, G-8, G-9. The ledge and its red arrow show the drop south. The 3D view shows a sheer face of about 4.5 yalm, so the way does not lead back up. This is why `reach` calls the north exit not reachable from the south one.
- North chamber to the east tunnel: H-7, I-7, J-7, J-8. It ends for people at the rock face in I-7; the upper tunnel behind it is pale. No arrow, as nobody is known to stand on top.
- South chamber to the south exit: G-10, H-10, H-11, G-11, G-12. Open; the arrow and name are clear.
- South chamber through the door to the south-east end: H-9, H-10, I-10, J-10. The opening in the wall is at the door; the way ends at a wall line where the ground stops.

## Tools

- `lint`, `doors`, `labels`, `leaders` and `decor-check` are clean.
- `reach`: the north exit and the upper east tunnel, both explained above.
- `drops`: four spots beside walked floor, 0.9 yalm at most, and all but one about 1 yalm long. The longest, in I-10, is a low shelf at the foot of the wall. None needs a line (W-05).

## Unsure

- The ends in J-10 and J-8 are closed by E-01. The data stops there with no exit, and the cartographer asks the editors whether they should stay closed.
- The lava is a darker ochre (M-04). Without a game map or a name, a player may not know at once that it is lava.
- That nobody can climb the faces in G-8 and I-7 comes from the data and the 3D view; nobody has tried it in the game.
- The subtitle "Map #1 - Entrance" comes from `zone.json`; nothing in this folder confirms it.
