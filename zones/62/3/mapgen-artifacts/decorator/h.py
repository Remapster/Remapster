import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='decor-empty':
        e['text']="decor.svg and labels.json are empty on purpose. The lava is the cartographer's: the small pools are brown pits, and the two lakes have only their outline, with no fill, as the remark lava-lakes asks. The game map tints the lakes gold; that is left out on purpose. Besides the lava the game map draws no landmark and prints no name but the title. The one way out, the gate at 1376,576, is a passage to 62/1, and passages get no label (E-04). The texture shows no stairs."
    if e['id']=='no-one-way-arrows':
        e['text']="stops.geojson lists two drops, and neither gets a red arrow. The one at 1142,885 is a bank of 1.8 yalm along the tunnel's wall, with a way back. The one from 672,1312 to 736,1248 is the straight edge of a flat lava sheet under the rock, as the 3D view shows; there is no ground there."
    if e['id']=='south-chamber-object':
        e['text']="A narrow, tall slab of gold and white ornament, about 6 px wide on the map, stands on a rock shelf at the south side of the round chamber, near 800,1584. Small carved stone posts stand before it at y 1571. The game map shows neither the chamber nor these things, and no file names them, so they are not drawn."
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, map 62/3 (Halvung), r0 of the regeneration run

No open findings and no feedback for the decorator. `decor.svg` and `labels.json` stay empty, as in the last run. Only the handoff and this report changed.

## Checked
- The two lava lakes, F-10 to H-11: by the cartographer's remark `lava-lakes` they are no longer pits. In the preview they show the ochre of the land, with their outline and pillars. They get no gold, fill or edge from me, though the game map tints them gold. The small pools stay brown.
- The gate in K-5: the short way on past 1376,576 is open and fades out. It is a passage to 62/1, so it gets no label and no arrow.
- The whole preview beside the game map: besides the lava, the game map has no landmark, and no name but its title.
- Stairs: the texture shows no lines across the climbs, so the slopes are ramps.
- Drops: `stops.geojson` lists two, and neither gets an arrow. One is a low bank along a tunnel wall at 1142,885, with a way back. The other, near 736,1312, is the edge of a flat lava sheet under the rock; the 3D view now confirms that.

## Unsure
- In the south chamber a tall gold and white slab stands on a rock shelf near 800,1584, with small carved stone posts before it. I cannot tell what it is, and the game map does not show it, so it is not drawn. An editor may want it as a landmark.
- The pillars in the two lakes now have the same colour as the lava round them, so only their outlines tell them apart. That follows from the remark; I changed nothing.
""")
