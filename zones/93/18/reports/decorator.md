# Decorator, map 93/18, round r0

There were no remarks and no findings.

**Result:** `decor.svg` has no shapes and `labels.json` no labels. This is on purpose.

- **Water:** none in the brief, the game map or the texture.
- **Landmarks and decorations:** the game map draws only the outline of the cave, so nothing is added (T-06). The winches, spoil heap, shed and lean-to in the hall are in the data only.
- **Stairs:** none. The south-east tunnel climbs about 24 yalms, but the texture shows no steps: it is a ramp.
- **One-way arrows:** none. People could drop from the four rock shelves, but by the height map nobody gets onto them.
- **Labels:** the game map prints only the title, which mapgen adds. There are no exits, and passages get no label.

I looked at the preview of the whole map beside the game map. The five rock pillars have the paper colour inside and read as solid rock.

## Unsure

- Whether the editors want the two winches as landmarks. They are the largest objects in the hall, but the game map leaves them out.
- Whether the shelves are truly out of reach. The slopes I sampled are 53 to 73 degrees, over the 50 degree limit, yet `walkable.geojson` joins the shelves to the hall.
