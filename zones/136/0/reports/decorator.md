# Decorator, map 136/0, r1 of the regeneration

There were no findings for the decorator and no feedback in either round.

## This round (r1)

- The drawing lost floor-5, the floor of the high ledge in the south-west (F008). Nothing of the decor or the labels lies there. In the preview the ledge is even bare paper between its two cliff lines.
- The area high-ledges is gone from the drawing, so its empty group is gone from `decor.svg` too. No shape and no label changed.

## Round r0

- **What changed in the floorplan**: the high terrace in the north-east has no floor any more (remark north-east-terrace-no-floor), and the third hole is a little smaller. Nothing of the decor or the labels lies on either, and the coast beside the terrace is as it was. The decor and the labels are unchanged.
- **Drops looked at**: `stops.geojson` lists 53 drops, which the earlier report did not mention. I looked at all nine deep spots and at three of the shallow ones in the 3D view, from below; all drops were compared with the unseen walls. No arrow was added: see the handoff cliff-drops.
- The old drawing was not in `previous/`, so the changes were taken from the brief and seen in the preview, not from a diff.

## On the map

- **Water**: the Sea of Shu'Meyo, along the drawn coast and out to the edge of the map. The coast goes on a little to the north-east, as on the game map. The three grey shapes on the game map are pits; mapgen fills those.
- **Landmarks**: six stone towers, four round and five squat black structures, two gates, the front of the black fort.
- **Labels**: Xarcabard [S], west of the way out; Batallia Downs [S], south of the tunnel's end; Sea of Shu'Meyo, as given in water-names.json. The game map prints no other names.

## What the checks still list

- `decor-check`: the four gate posts and the black fort lie on walls. That is meant.
- `labels`: two grid lines touch the text box of the sea's name. Its place is the given one.

## Unsure

- **The nine deep cliff drops**: the data has an unseen wall at each rim, yet the simulated walker got down. I read that as a slip of the walker. Only a try in the game would settle it.
- That people can fall through the three holes is likely, not proved.
- The towers are drawn from above, not from the side as on the game map, so that their rooms stay visible.
- The black structures are not on the game map. If they are too much, they can go.
- North and south of the drawn coast nothing shows where the shore runs. The edge of the water there is a guess.
