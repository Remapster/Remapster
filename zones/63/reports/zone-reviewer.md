# Zone review r0, Lebros Cavern (63)

The ten maps fit together: all 23 passages lie where the other map has them and are open on both sides, no floor is on two maps but the strips at the doors, and there are no names to compare. What does not fit is the lava: the same pools are ochre with a wall line, ochre with a thin edge, empty, brown like the gorges, or missing. Some passage sides are dashed on one map and solid on the other.

## What I am unsure of

- **The look of lava.** The style guide only says that lava stays ochre. I took the way of 63/2 and 63/4 as the model: wall line, floor cut out, ochre fill. The brown of a pit (W-12) would also be possible, as on 63/7 and 63/8. An editor may want to settle this before the fixes.
- **The gorges.** They have lava at the bottom too, but 27 yalms and more down. All six maps with a gorge draw it brown, so I left it. The lava halls on 63/2 and 63/4 stay ochre: the game map tints them.
- **The missing pools.** The game map leaves out nearly all the small pools, on every map. I ask for them because six maps (1, 2, 4, 7, 8, 10) already draw theirs, and they are drops of about 3 yalms. Leaving them out on all maps would be just as even.
- **The walkable floor in the pools.** `walkable.geojson` counts a flat sheet at the bottom of the pools as floor. I took it for the lava, not for a way. I did not test it in the game.
- **Positions of the missing pools** are read off the texture, good to a few px.
- **Dashed or solid passage sides.** By E-02 rock over a way means dashes, which could speak for dashes everywhere. I asked for solid, as most strips are.

The passages were compared by their strips and by eye at zoom 2, not each at full size.
