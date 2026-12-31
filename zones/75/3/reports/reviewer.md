# Review r0 of 75/3, regeneration ticket #813

No findings. All 25 cells were looked at. The remark platform-stencil is followed: teleporter-w, -e, -nw, -ne, -sw and -se are the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles where the remark puts them. The twelve old shapes are gone; they are all that `gone.md` lists. At (896, 896) I laid the stencil beside the texture closely: it fits the platform.

## Routes

The map has no exit and no passage, so the walk starts in the north hall and ends at the teleporters.

- North hall to teleporter-nw: H-6, G-6, F-6, F-7, G-7. Clear.
- North hall to teleporter-ne: H-6, I-6, J-6, J-7, I-7. Clear.
- North hall to the middle chamber: H-6, H-7, H-8, through _23s and up the stairs. The cross reads as walls to walk round.
- Middle chamber to the west hall and teleporter-w: H-8, G-8, F-8, G-9. Clear.
- Middle chamber to the east hall and teleporter-e: H-8, I-8, J-8, J-9. Clear.
- Middle chamber to the south hall: H-8, H-9, down the stairs and through _23r. Clear.
- South hall to teleporter-sw: H-9, G-9, G-10, F-10, H-10. Clear.
- South hall to teleporter-se: H-9, I-9, I-10, J-10, I-10. Clear.

## What the checks flag, and why it is fine

- **Four loose ends (wall-1, wall-2)**: the arms of the cross, which end at columns.
- **Doors _23n, _23o, _23m, _23p, "no line"**: each lies 3 px beside its opening, and the way is open.
- **Drops of about 15 yalm along the hall walls**: columns that stand against the walls, cut off high up. In the north hall the height map shows each one; the other halls have the same pattern. They are no ledges.
- **One island**: the map has no exit and no passage.

## What I am unsure of

- **Hall walls**: in the north hall the drawn line runs about 4 px outside the inner face of the wall in the height map, on the outer edge of the texture. It agrees with the outline of the game map, so I raised nothing.
- **Red dashed lines (E-13)**: the teleporters lead to 75/2 and 75/4, and the map shows no such line. compose draws them from `jumps.json`, which is not in this sandbox, so I cannot tell whether one is due.
- **Likeness to 75/1 (Z-01)**: its files are not in this sandbox, so plinths, columns and the size of the stencil are not compared with it.
- **Columns in four chambers**, at (832, 832), (1216, 832), (832, 1280) and (1216, 1280): not drawn, though those of the halls are. They are small enough to leave out (W-08).
