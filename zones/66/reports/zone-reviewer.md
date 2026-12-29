# Zone review r0, zone 66

I looked at all ten maps whole beside their game maps, at zoom 3 beside the texture maps, and at the spots that differ in 3D. The 21 passages of `passages.json` line up and are open on both maps. No map has labels or exits, and neither has any game map.

## What I am unsure of

- **Trees.** Only 66/9 draws the big conifers. The style guide lets a dungeon have the trees that grow in it, so I asked the other maps for theirs (low). The halls are small and the stencils large, so the maps may get crowded. Taking the six trees off 66/9 would make the zone even as well; the editors may prefer that. I found the trunks as rings in the height map and saw only some of them in 3D, so the role has to check each. 66/5 shows no such rings.
- **Water on 66/2 and 66/7.** The game map of 66/7 draws the pool's outline without green, unlike that of 66/5. In 3D it is the same dark water with floating leaves, so I judged by that.
- **Dashed tunnel sides.** I looked at two of the doors in 3D (66/1 to 66/4, 66/8 to 66/7) and took the others to be alike, as each passage but one is listed as a door in a tunnel. Three maps set `data-covered="no"` on purpose; I do not have their reasons.
- **Bridge positions** are read off the texture maps and good to about 3 px.
- `passages.json` lists a second passage between 66/1 and 66/4 as stairs, at height 13.7. It lies at the same spot as the door _1u3, above it, and I took it for the tunnel's rock and not for a way.
