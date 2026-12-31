# Decorator, 261/0 Ceizak Battlegrounds, regeneration, r0

No findings and no feedback for the decorator. The two points of the ticket:

- Woods (#277): all 15 wood outlines now have the tree `tree-adoulin` in place of `canopy`. The outlines are as they were.
- Banner (N-16, #411): the banner of Adoulin stands at full size in the north-east, L-3 to N-6, above the name Western Adoulin. It is the first place that `svgq.py banner` gives, the nearest to the exit. That command names no label to take out.

Water, landmarks, single trees, palms and labels are as in the last run. `svgq.py labels` finds all 7 labels clear. `decor-check` lists only the two gate towers, which lie on the road's walls on purpose.

## The map

- Water: the Senroh Sea, along the coast and the three beaches, out to the edge of the map.
- Landmarks: the giant tree in the north clearing and the two gate towers on the road to Western Adoulin. The game map has neither.
- Labels: Yahse Hunting Grounds three times, Western Adoulin, Sih Gates twice, Senroh Sea.
- No stairs: the ways are natural ground, and no treads show in the texture.

## Unsure

- The ten single trees stay the plain `tree`, and the giant tree stays `canopy`: the ticket speaks of the woods, and the game map draws the single trees differently from the woods.
- The south-east end of the wood at (1080, 1315) has no trees, though the game map has some there: compose finds no room between the walls. A larger outline did not help, so the old one stays.
- Yahse Hunting Grounds stands three times (E-05: more than 160 px apart); the game map prints it once.
- Senroh Sea stands 36 px lower and 16 px farther right than water-names.json gives, to clear a grid line and the headland.
- The coast ends where the data ends. The sea beyond both ends has no line and only fades.
- The gate towers are drawn a little larger than true, so that they can be seen.
