# Apollyon, map 38/105: decorator, r0 of the regeneration

## Changed in this run
- F001: one rock for the pair south of the west mound, at (529, 1243).
- F002: one tree in the south leg of the south field, at (1224, 1455), 32 px south of its true place. A second one does not fit beside the bones.
- F003: the four arches have a light base edge, dark wings and a short dark corner at each pier, so their sides read as open.

## The remarks
- `decorator:mesh-marks-at-edges`: done. The 26 net marks were already in the files. I compared each with the list: place, stencil, angle and mirroring all agree, and each foot is within 3 px of the edge line. I changed none.
- `decorator:wood-round-the-arena`: nothing to draw. The earlier run looked at all four fields and found loose groups of trees on open floor, no wood round the rim. The two 3D views of this run, both on the south field, show the same there.

## As before
- The three giant skeletons, 38 trees in all and 5 rocks.
- No water, stairs or one-way arrows: the data shows none.
- `labels.json` stays empty: there is no game map, and no file here names a place on this map. The one exit in the brief is a spot inside the zone, with no label in `exits.json`.

## Unsure
- Trees: the data has 77, and 38 are drawn, moved by up to about 32 px. More would crowd the fields.
- The green and the grey trees have the same stencil, so the map does not show which are green.
- The two grass mounds are not marked. Their trees stand there.
- How people get from one field to the next is not in the data, so nothing shows it.
