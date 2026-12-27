import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map follows the style guide of today: straight built walls, uneven garden wall, natural and built floor, covered and faded ways out, the pool in the pond colour, one exit label. It has no hole or pit, as the data has none. Four small blemishes are left, three of them for compose."
d["new"]=[
{"role":"decorator","cell":"I-8/a4","box":[1090,1060,1112,1074],"ids":["drop.gallery"],"severity":"low","category":"correctness","title":"The red arrow's tail starts on the outline of a solid bay",
 "text":"The tail of drop.gallery begins at about (1104,1067), on the front of the solid bay wall-t8d1a8, so the arrow seems to come out of the stone. E-09 has the tail on the level people come from. The clear gallery floor here is west of that bay, between about x 1072 and 1094. Right: the tail stands on that floor and touches no line, and the head stays in the garden clear of palm.6 (995,1066) and the south wall. If the stencil at its own size fits nowhere on the gallery's edge that way, say so in the reply."},
{"role":"compose","cell":"H-8/d4","box":[1026,1052,1112,1084],"ids":["drop.gallery"],"severity":"low","category":"design","title":"The red arrow's light border bleaches the walls it passes",
 "text":"The soft border of drop.gallery is laid over the lines, too: the gallery's edge at (1068,1070), the bay's front at (1105,1069), the south wall at (1031,1081) and both shore lines of the channel turn pale grey-brown there. L-06 lets the light round a symbol take away fills, but no line. Right: the border lightens floor and water only, and the wall lines keep their ink. Also in: I-8."},
{"role":"compose","cell":"I-8/a2","box":[1098,989,1106,995],"ids":["floor-2","floor-1"],"severity":"low","category":"design","title":"A lighter wedge at the east end of the bridge",
 "text":"The bridge's floor changes tone along a slanted line from (1101,989) to (1099,994): east of it the floor is clearly lighter, up to the end at x 1106. The slant is the edge of floor-1 and of the water under the bridge, not a step: the garden height map falls evenly there. Right: the bridge has one tone up to its end, or changes straight across its length, and what lies below does not show through."},
{"role":"compose","cell":"I-8/a2","box":[1096,985,1109,999],"ids":["wall-t34ce4","wall-t6ae6a"],"severity":"low","category":"design","title":"The bridge's two edges are cut off square in the garden",
 "text":"wall-t34ce4 and wall-t6ae6a end in the open garden at about x 1107, at full width and square. No line is within 6 px of the ends, and it is no door. W-10 has such an end taper to a point. In map.svg both are plain 27 px strokes with butt ends, so the taper was not applied; that they are shorter than its 28 px may be why. Right: both east ends run out to a point, with the way off the bridge open as it is."}]
d["coverage"].update({
"H-8":"pool, island and tower foot match the data; garden wall uneven, gallery edge straight-built; the arrow's border bleaches lines",
"I-8":"bays and stacked east ways right; arrow tail on the bay's line, bridge end has a lighter wedge and square line ends"})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 151/6, regeneration ticket

The map has what the ticket asks for: walls, floors, exits and labels follow the style guide of today. The data has no hole or pit, so none is drawn. Four low findings: one for the decorator, three for compose.

Unsure of:
- The red arrow says that players can drop from the gallery into the garden. The height map shows an open edge of about 16 yalms and the roles found no railing, but the game map marks no drop. Somebody who knows the place should confirm it.
- There is little room for the arrow at its own size. The decorator may find no better place.
- palm.7 stands about 16 px from its true place to make room for the arrow. I let it stand; if the arrow moves, the palm can go back.
- Why the bridge's ends are not tapered, and why its floor has a lighter wedge, is read from map.svg and the pictures, not from how compose works.
- I take the 46 drops the tool lists without a line for palms, squat plants, sills and shelves, as the handoffs say. I compared them with the pictures as a whole, not one by one, and did not look in 3D.
- The bends of the north-east and east ways past their openings have no data here; they could only be compared with the game map.
""")
