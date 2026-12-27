import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map follows the game map and the data closely: both halves of the cave, all three exits, all eight passages, and the three exit names are there, and no wall closes a way that is open in the game. The three one-way drops, the mound and the pits agree with the heights. Only blemishes are left: no tone by height, and red arrows that are crowded in their tunnels."
d["coverage"]["G-7"]="mound agrees with the heights: about 4 yalm up, ramps at the west and north gaps; the two loose ends lint names stand beside the north ramp and are right"
d["coverage"]["J-6"]="ledge-2 stands on a real step of 6 yalm, seen in 3D; arrow points down it, its border fades the walls"
d["new"]=[
{"role":"cartographer","cell":"H-8/b3","box":[968,896,1024,1064],"ids":["floor-1","floor-8"],"severity":"low","category":"design",
 "title":"The floor has the same tone at every height",
 "text":"H-01 and H-02 ask for darker low floor, lighter high floor, and a long ramp that goes from shade to shade. Here the plain floor colour is the same (234, 200, 131) in the chambers at 0 yalm, in the tunnel at F-5 at about 20 yalm and in the tunnel at L-7 at -10 yalm; the tunnel at H-8 falls from 0 to -20 yalm with no clear change. mg tone shows why: no height is set, so the range runs from -60 to 60 yalm, one step per 15 yalm. Look whether a narrower range helps, for instance lowest -20, main 0, highest 40, so that the way down at H-8 and the climbs to the three exits show. The chambers stay plain. If the tone does not change on tunnels that are one floor with the chambers, say so in the reply. Also in: C-9, F-5, L-7, M-10."},
{"role":"decorator","cell":"K-7/b4","box":[1364,908,1470,944],"ids":["drop-middle"],"severity":"low","category":"correctness",
 "title":"The arrow drop-middle starts and ends on the south wall",
 "text":"The tail of drop-middle lies on the wall line wall-t8100f at about (1367,925) and its tip on the same wall at about (1463,935). E-09 wants the tail on the high floor and the head on the low floor. Both ends are off to the same side, so moving the arrow about 5 px north, with the same turn, should bring both onto floor. The wings stay wider than the tunnel, which is the stencil's own size and not part of this finding."},
{"role":"compose","cell":"J-6/b2","box":[1224,716,1340,762],"ids":["drop-north","drop-middle","drop-south"],"severity":"low","category":"readability",
 "title":"The light border of the red arrows fades the walls of narrow tunnels",
 "text":"L-06 says the paper shining through round a symbol takes away from fills but from no line. Round all three red arrows the wall lines and the ledge under the arrow turn pale grey-brown, so the tunnel looks half rubbed out just where the drop is. Right would be walls and ledge at full strength, with the border on the floor only. The arrowhead, 21 px, is also wider than these tunnels, about 18 px; whether a smaller arrow is allowed there is for the editors. Also in: K-7, K-9, L-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 198/15

Three findings, all low. I looked at all 41 cells.

## Unsure

- **Tone by height.** I read the cause from `mg tone` and the colours in the map. I did not try other heights, so I do not know whether a narrower range changes the tunnels.
- **Pits.** The five pits are drawn as pits (W-12). The data does not say whether the game moves people who step in to map 198/16. If it does, they are holes (W-11). Somebody who knows the zone could settle it.
- **Red arrows.** The stencil is wider than the tunnels it stands in. The style guide has no smaller one, so that is for the editors.

## Looked at and found right

- The three ledges across tunnels (J-6, K-7, K-9) are not on the game map. The height map has a step of about 5 to 6 yalm at each, and the 3D view shows a rock face from the low side.
- Door _nio is the mouth of a bone hut in the end chamber at F-8. No gap in the rock wall is needed.
- `measure.py drops` lists 358 drops with no line. I did not go through them one by one. The tall ones I compared with the pictures are pillar feet, huts, fossils and rims of wall rock, which get no line.
- The two loose ends that lint names are the ledge ends beside the mound's north ramp.
""")
