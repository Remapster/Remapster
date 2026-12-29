# Ghoyu's Reverie, 129/17: surveyor, r0

## Trim

One trim, `cave`, shows the whole map: no floor people walk on lies over other floor, except at two overhanging ledges.

- `cut` 3 yalms over the floor: the rock ceiling.
- `notfloor` on four rock meshes: the tops of the boulders in the caverns and of the pillars in the chasms. Nobody can get up there. The rocks themselves stay in the picture.

The cover passes: 98.8% visible. What stays hidden is a thin edge under the sloping tunnel walls, the ground inside boulders, and a strip under each of the two ledges.

## What to know

- Five chasms cut into the caverns, four of them 24 yalms deep and the southeast one 16. The data counts parts of their bottoms as floor. I left that as it is, since the style guide does not list a chasm's bottom as no floor. The wall lines therefore miss part of the lips.
- I tried marking the bottoms as no floor: the lips were then traced more fully. If the reviewer or the editors rule that a chasm's bottom is no floor, two `notfloor` operations do it.
- Each of the two tunnels between the north and south caverns has a drop of 6 to 7 yalms across it, which the game map does not show.
- `waist_yalm` 0.6 gained one line, so the wall line settings stay at their defaults.

## Remarks and findings

None in this round.

## Unsure

- Whether players can fall into the chasms. The data does not say; I take them as out of reach.
- That the two ledges work one way only is read from the heights, not tested in the game.
