# Decorator's report, 208/1 Quicksand Caves, r0

- There were no remarks and no findings.
- Water: none, on the game map or in the data. Landmarks: the game map draws none.
- Names: the game map prints only Eastern Altepa Desert, twice. Both stand where it prints them, with its line break. Cloister of Tremors, from `exits.json`, is not on the game map; it stands above its tunnel.
- The arrows start just past the drawn end of each way.
- Stairs: none. The three climbs are ramps.
- Decoration: six rows of eggs in the middle east chamber, from the texture.

Unsure of:
- Whether the egg rows are wanted, as the game map does not show them. To remove them, take out the ids `egg-rack-*` and `egg-*`.
- Whether the slab tops at the south ends of the two halls should have red arrows. I left them out, see `handoff.json`.

## r1

- The cartographer added a fourth slab top in the south-west corner of the great hall and of the square hall. None of the decor or labels touches it, so nothing of mine changed.
- The new slab tops get no red arrows either, for the same reason as the others.
