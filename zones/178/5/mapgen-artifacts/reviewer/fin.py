import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['J-11']="round chamber closed, wall smooth; the rest is bare paper"
d['coverage']['H-6']="both round chambers closed towards each other, as in the data; both platforms sit about 3 px too far out, raised"
d['summary']=("The map follows the game map closely: two mirrored halls with their round chambers, corridors open throughout, "
 "walls joined, eight basins filled up to their line, no name or exit missing. "
 "One blemish: the round warp platforms stand about 3 px too far from the middle of the map.")
d['new']=[{"role":"cartographer","cell":"H-6/a4","box":[930,808,1118,858],"ids":["ledge-1","ledge-2"],
 "severity":"low","category":"correctness","title":"Both warp platforms stand about 3 px too far out",
 "text":("ledge-1 is a circle round (960, 832), ledge-2 one round (1088, 832). In the height and texture maps the platforms are "
 "round (963, 832) and (1085, 832), with the same radius of 16 px, and the game map agrees. So the 2 yalm drop on the inner side "
 "lies outside the line, which is what the drops check reports at (978, 808) and (1070, 808). Right: move the two circles 3 px towards x = 1024 "
 "and leave the ramps' feet at x 936 and 1112; the ramps' sides then meet the circles at about x 949 and 1099. "
 "The decorator's lines warp.west.ramp-top and warp.east.ramp-top (now at x 946 and 1102) must follow to those points. Also in: G-6, G-7, H-7, I-6, I-7.")}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 178/5

All 35 cells looked at; one finding, low, for the cartographer: ledge-1 and ledge-2 stand about 3 px too far out.

## The checks

- lint: the four loose ends are the sides of the two warp ramps, open on purpose.
- reach: the two halls have no way out or to each other. The data shows none and the game map draws none, so the handoffs' reason holds.
- drops: the six with no line are the two platforms, covered by the finding. Those I saw listed with a line just off are at the rock knobs along the walls, which are smoothed as on the game map.
- doors, labels, leaders, decor: nothing flagged. The map has no labels but the title; the game map prints none.

## Unsure

- **Are the basins water?** The data says so and the game map fills them grey-green, so the pond colour stands. In the 3D view they look like dry, dark shafts about 3 yalms deep, with a grille at the back. If the editors take them for dry, they would be pits (W-12).
- **Built or natural walls?** All walls are drawn built, straight and smooth. The halls are regular and the game map draws them so, but the ground in the 3D view is rough stone and the walls have rock knobs. I left it as it is. It should be the same on the other maps of the zone, which I cannot see from here.
""")
