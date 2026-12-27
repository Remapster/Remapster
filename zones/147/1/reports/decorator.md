# Beadeaux, map 147/1: decorator, r0

There were no remarks and no findings.

**Drawn**
- The mud ways and mud flats, as a flat green fill, as the game map has them. The fill follows the cartographer's banks, stays just inside them, and leaves out the bridges, the ramp and the islets.
- The five furnace huts on the south island, as a landmark (two circles each). They are not on the game map.
- The exit label Pashhow Marshlands, the only name on this map. Its arrow now starts where the drawn mud way ends.

**Left out on purpose**
- Stair lines on the four ways down to map 147/15: they are smooth earth ramps.
- The other huts, boulders and trees, as on the game map.
- Labels for the burrows: neither the game map nor the brief names them.

**Unsure**
- The colour of the mud. It is mud, not water, and has no class of its own. I took `rm-f-pond`, which is nearest the game map.
- The green ends in a straight edge at the west exit, while the ground beside it fades.
- Whether the furnace huts should stay, as the game map does not show them.
- The game map prints "Pashhow Swamp"; the label has the zone's name from `exits.json`.

# Round r1

- F004, partly: the mud fill is drawn anew from the cartographer's own points. The wide pale gaps are gone. Hairlines under about 1 px remain in places, because compose paints this fill over the walls and wobbles only the walls. The rest is compose's part (handoff `mud-over-walls`).
- The fill leaves the new ramp and the six new islets free.
- Labels, furnace huts and the ways down are unchanged.
