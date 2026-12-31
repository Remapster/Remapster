import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The four areas have the right shape: every rim lies on the edge of the ground, is closed all round, and all floor inside is open. Windmills, towers, pillars and platforms are at their places and read well. One windmill in the east touches the rim and looks like a wall there; the rest are blemishes."
d['remarks']={"decorator:wood-round-the-arena":"followed: the 3D views of the west, south and east areas from outside, and of the north area from above and within, show bare grass edges over open air and no wood, so there is nothing to draw"}
d['coverage']['F-9']="south-tree-1 hides a piece of the rim, south-tree-2 runs into south-rock-1; the rim itself is on the data's edge"
d['coverage']['K-9']="inner bay of the rim follows the data; the small gap at (1424, 1096) is about 4 by 2 yalms and rightly stays floor"
d['new']=[
{"role":"decorator","cell":"K-8/b1","box":[1376,980,1420,1042],
 "ids":["east-windmill-1","east-windmill-1-door"]+[f"east-windmill-1-{k}-{i}" for i in (1,2,3,4) for k in ("sail","arm")],
 "severity":"medium","category":"readability","title":"The north-west windmill's upper arm joins the rim and reads as a wall",
 "text":"The tip of east-windmill-1-arm-4 at about (1406, 984) runs into the rim wall-teb336, in the same dark ink and nearly the same width. Tower and arm together look like a wall that comes down from the rim across the way out of the north-west arm, and only a narrow gap seems left on the west side. In the data the way is open on both sides: the real base is only about 20 px wide round (1398, 1030), with some 40 px of floor between it and the rim to the north. Right would be the whole windmill, unchanged in shape and alike to the other two, about 10 px farther south, so that at least 8 px of floor show between the arm's tip and the rim. Its foot is then at about y 1050, still on the real spot and clear of the hole wall-tcf41d."},
{"role":"decorator","cell":"F-9/b3","box":[712,1140,786,1246],"ids":["south-tree-1","south-tree-2","south-rock-1"],
 "severity":"low","category":"readability","title":"One tree hides the rim, the next one runs into a rock",
 "text":"The crown of south-tree-1 lies across the rim from about (718, 1158) to (738, 1173) and covers the corner where the north-west arm meets the main ground, so the line seems to pass through the tree. The branches of south-tree-2 overlap the left edge of south-rock-1. The feet of the trees are at their true places. Right would be south-tree-1 about 10 px farther south-west, where the arm has free floor, and south-rock-1 about 6 px farther east, so that rim, tree and rock can each be seen alone."},
{"role":"decorator","cell":"I-5/d3","box":[1202,626,1230,654],"ids":["north-platform","west-platform","south-platform","east-platform"],
 "severity":"low","category":"design","title":"The four low platforms have an outline",
 "text":"Each stone platform is half a yalm high and people walk onto it from all sides. By W-05 a platform up to about 1.5 yalms has a line only where the game map draws one, and this map has none. The brown squares north-platform, west-platform, south-platform and east-platform close it off between the pillars. Right is the laid floor alone, which already shows as a light square, with its four pillars kept as they are. Also in: J-5, E-6, G-9, G-10, L-8, M-8."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
