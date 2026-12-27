# Decorator, map 177/7, rounds r0 and r1

There were no remarks and no findings.

## Drawn

- Stairs on the way north: 40 lines from wall to wall, fanned in both bends. Texture, height map and 3D view all show steps there.

## Left out

- Water, gold buildings, landmarks: the game map shows none, and the data has no water.
- Labels: the game map prints no name but the title, and the map has no exit. The passage to map 177/1 gets no label (E-04).
- The middle chamber: its floor rises a little at the east end, by about half a yalm, with no lines across it in the texture. It stays plain floor.
- Cracks in the floor of some cells and of the west corridor: the game map does not show them.

## Unsure

- The four pillars in each corner chamber are real and people walk round them, but the game map draws none. I left them out.
- In the bends the lines are closer than 4 px at the inner wall and wider than 6 px at the outer one. A fan cannot avoid that in so tight a bend.

Checked: `decor-check` finds nothing, and I looked at the preview of the whole map beside the game map.

## Round r1

No findings or remarks for me. The drawing changed in two places: the eight cells are crosses now, and the way to map 177/1 begins at y 812 and fades out.

- Nothing of mine lies in the cells.
- The last four treads touch the changed way. They still run from wall to wall, so `decor.svg` and `labels.json` are unchanged.
- The last tread, at y 829, lies at the start of the fade and does not fade with it. It is faint and reads well in the preview, so I left it.

`decor-check` again finds nothing, and I looked at the new preview beside the game map.
