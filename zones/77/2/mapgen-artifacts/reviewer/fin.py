import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The rooms, partitions, doorways and both halls match the traced walls, all eight doors are open, and the six ways closed by a line are closed door leaves in the game's geometry. The two lower terraces are out of reach and pale, with a full line at the stage. Only one blemish: the free ends of the partitions are cut square."
ids="wall-tc6a2b wall-tc4450 wall-t36481 wall-t23a22 wall-tc0cc1 wall-tf21f4 wall-t22eb8 wall-t59be9 wall-t5532f wall-t30495 wall-tabc94 wall-tbb1ac wall-t05298 wall-t816c4 wall-tc4948 wall-tb15be wall-t1ae68 wall-tb5878 wall-t0a67a wall-tb51e6 wall-t82d61 wall-t3d0f2".split()
s=open('drawing.svg').read(); assert all('id="%s"'%i in s for i in ids)
d['new']=[{"role":"compose","cell":"G-5/c2","box":[892,608,956,672],"ids":ids,"severity":"low","category":"design","title":"Free ends of the partitions are cut square","text":"The partitions inside the eleven rooms end in the open, but keep their full 3 px width and are cut off square, for example at (896,612), (896,668) and (924,640). W-10 asks for an end that tapers to a point, or to half its width on a short built wall. Their position and length are right; only the ends of these lines should narrow. Also in: I-5, G-6, J-6, I-7, H-8, I-9, G-10, J-10, G-11, I-11."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 77/2

One finding, `low`, for compose: the free ends of the partitions are cut square (W-10). Nothing sends the map back.

## Routes

The map has no exits, passages or names, so the walk starts in the north hall.

- North hall to the northern pillar room: F-6, G-6, G-5, G-4, H-4. Open all the way, partitions can be walked round. Nothing raised.
- Northern pillar room to the north-east pillar room: H-4, H-5, I-5, I-6, J-6, K-6, K-7. Open. The side room in J-5 is entered from I-5; its south way ends at wall-1.
- North hall to the south: G-6, G-7, H-7, H-8, H-9. Open; H-8 is one of two links between the halves.
- North-east to south-east pillar room: K-7, K-8, K-9. Open, the second link.
- South-east pillar room to the south hall: K-9, K-10, J-10, I-10, I-9, H-9, G-9, G-10, F-10. Open.
- South hall to the southern pillar room: F-10, G-10, G-11, G-12, H-12. Open. H-11, I-11 and J-11 hang on G-11.
- Long rooms H-6, J-7 and J-9 are dead ends: each has a line across at one end. Cleared up in 3D for J-7 and H-6: a closed double door stands there.
- Both halls, west side: the stage ends in a full line, and the pale terrace lies 4.5 yalms lower. Cleared up: `stops.geojson` has an unseen wall along the whole edge, both ways, so no arrow.

## Checks

- Reach, doors, labels, leaders and decor-check are OK. All of the 33 loose ends that lint lists are partition ends, which are free in the data too.
- Drops: the 0.7 yalm steps are low edges in H-7 and H-9, under the height that needs a line. The 1.1 yalm ones lie at the foot of the arcade round the terraces, out of reach.
- Drawn and traced walls were compared by script east of px 640, with a limit of 5 px: no partition or room wall is missing or invented. The few differences are at door openings, the simplified stage curve and wall columns beside the terraces.

## Unsure

- Whether the six closed door leaves (wall-1 to wall-6) ever open in the game. I looked at two of the six in 3D (wall-2 and wall-3); the data has no door at any of them, so a line is right by E-01. An editor who knows the zone should say.
- There is no game map, so names and landmarks could not be compared with anything.
""")
