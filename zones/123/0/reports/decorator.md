# Decorator report, 123/0 Yuhtunga Jungle, r0 of the run of 2026-12-31

## This round

- **Signs (F010):** the two hand-drawn second arrows to Yhoator Jungle are gone. The two labels stay in `labels.json`, as mapgen makes the signs from them. A notch in the wood `wood.south-east` keeps trees off the end of the fourth way, which the old arrow had done until now.
- **Wood south of Hidden Valley (F006):** the leader of Hidden Valley goes up at x 760 in place of x 735. It is clear of the pool, and the wood now has trees up to about x 750.
- **Wood south of the maze (F008):** two single trees of `tree-jungle`, at 0.9 of their size, stand where the game map has two. The empty wood outline there is gone.

## The remarks

- **jungle-trees, woods:** the 14 other woods keep their `tree-jungle` and, but for the notch, their outlines. The two single trees are the only ones on the map, as their strip is too narrow for a wood.
- **no-palms:** no palm on the map.
- **outpost-cave-arrow:** the red arrow at the cave's mouth is unchanged.

## Unsure of

- The decorator's preview shows no signs, only the old labels and arrows, so I have not seen the signs.
- compose filled every wood anew, so its trees stand elsewhere than before, also in woods whose outline did not change.
- Between the leader of Hidden Valley and the covered way at x 777, and just south of the valley wall, the ground stays bare: no tree fits.
- The leader of Hidden Valley starts about 7 px west of the marker unity_junction at (767, 1420).
- As before: woods with covered ways in them are thin; the lone tree of the game map at about (963, 752) is not drawn; a hut stands in place of the game map's red square; nobody has tried in the game whether people can jump down the long ledges in F-10, G-11 and K-7.
- The leaders of Gemini Falls and Outpost end off the floor on purpose, on the water and at the hut; `svgq leaders` names both.
