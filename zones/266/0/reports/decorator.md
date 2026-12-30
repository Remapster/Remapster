# Marjami Ravine 266/0, decorator, r0

One remark, no findings. This run is for the two feedback files that changed on master.

## The remark
- **climbs-two-way-arrows**: done. Twelve red two-way arrows, in D-8, E-6, G-7, E-10, G-10, K-10, I-11, L-11, E-12, K-5 and twice in K-7, each with the position, turn and size the remark gives. I looked at each one close up. Each has one head on each side of the cliff, the cliff lines stay whole, and no arrow touches a tent or a second wall. There is no vine or rope. In G-7 the arrow stands between the two dashed sides and crosses no line, as the remark wants.

## Changed
- `decor.svg`: the twelve arrows, nothing else.
- `labels.json`: nothing.
- `handoff.json`: new entry `climbs-drawn`. `strip-south` is out, as the cartographer's remark strip-south-left-out settles it. The other four still hold.

## Checked
- The river, traced again from the new floorplan, has the same shape as in the decor.
- Nothing of mine stood on the strip in J-12 and J-13 that the cartographer took out.
- `decor-check` and `labels --full` report nothing wrong. `reach` still lists parts of the floor as islands, among them the ground beyond the climbs, as it does not count climbing.

## On the map, from the last run
- **Water**: the river with both branches, seven islets and two waterfalls (H-9, H-10).
- **Landmarks**: the mountain, eleven tents, and the throne on its dais in I-10. The tents and the throne are not on the game map.
- **Labels**: the two exits, Woh Gates and Dho Gates. The game map prints no other name.

## Unsure
- The arrow in G-7 is small (size 0.3) and may be easy to miss at half size.
- One-way arrows: none. The brief lists three possible drops (two in G-7, one in J-8), but `stops.geojson` has no drop on this map. I did not look at the three places again in 3D.
- Whether the tents and the throne help, or are more than the map needs.
- Whether a third fall belongs near (992, 1290), where the game map has a darker band.
- The dark wedge of tone south of the mountain still shows in my preview. It is F003, for compose.
