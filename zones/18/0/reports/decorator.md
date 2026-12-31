# Decorator report, 18/0 Promyvion - Dem, r0 of the run of 2026-12-31 for the regeneration ticket

I went on from the last decor. The three new remarks are done; there were no open findings.

## The remarks
- **spire-tower-from-front**: done. The Spire seen from above (spire-base, spire-rings, spire-core) is out. The stencil `spire` stands in its place, upright, 71 by 85 px, its foot at about y 1189. Floor is free on all sides.
- **spire-no-exit-arrow**: done. The exit keeps its entry and link, without an arrow. The name "Spire of Dem" has its middle at (1088, 1333), without a leader.
- **grid-signs-at-edges**: done, all 38, at the given places, sizes and turns. One is moved: the sign in H-9 has its foot at (1032, 1102), 4 px east of the given spot, because its bars lay on the floor west of it.

## Kept as it was
- The 16 platform symbols, the four mill towers and the three rings with posts.
- No water, stairs or red arrows. The exit is the only name.

## Checked
- I measured the bars of every sign against the drawn floor, and looked at the preview of all five parts and the Spire.
- `decor-check` and `leaders` report nothing. `labels --full` reports the name of the Spire, see below.

## Unsure
- The grid line at y 1344 runs through the lower part of the name "Spire of Dem", against N-04. The remark gives this place, so I kept it. About 12 px higher the name would clear the line, but nearly touch the island.
- The sign in H-9 fills its small bay, and its bars touch the outline on both sides. A narrower sign, such as the 32 px one in I-9, would have more room.
- The stencil of the Spire is filled with the light floor colour, not the paper colour the remark names.
- Still open from before: whether the editors want the platform symbols and the bare trees (handoff `platforms`, `left-out-small`).
