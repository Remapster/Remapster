import json
p='out/handoff.json';d=json.load(open(p))
d[0]['text']+=" The wall lines of under-crates add the wall of the ship behind the crates; the other lines are those of cabins."
d[1]['id']='barrel-racks'
d[1]['text']="The two long objects on the east side of the hold are racks of barrels (meshes tana001 and tana002), not rooms. The floor under them is not reached and stays covered."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Survey of 46/101, round r0

Two trims; the cover passes, each trim and the whole floor at 100%.

- `cabins`: the whole deck, everything above 4.8 yalms removed. Its operations, tracing and look are as they came. Only an `exclude` is new: the floor under the three crate stacks of the hold.
- `under-crates` (new): the same deck without the three crate stacks and their ropes, so that the floor under them shows.

## Why

With the trim as it came, the cover failed: 94.9% visible, 98% needed. All that was hidden lay under the three crate stacks. The game's data has them as doors (_1au to _1ay), so it counts the floor under them as reached. Seen in 3D they are solid crates, tied down.
Removing them in `cabins` would have passed too, but their outlines would be gone from the picture and the wall lines the cartographer works from.

## Remarks and findings

None for the surveyor. The cartographer's remark shut-door needs no trim: `cabins` has a wall line at the shut door in the north-west.

## Unsure

- Whether the crates are ever absent in the game, as they are doors in the data. If so, the open floor in `under-crates` is right for that time.
- Whether 220/101, the original, needs the same second trim. Its files are outside this sandbox.
- The rooms in the south-east and at the stern are not reached by any path in the data. Both trims show them.
- There is no game map to compare with.
""")
