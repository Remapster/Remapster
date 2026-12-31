import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="A closed arena with one open floor, a natural rim that follows the floor data, the face of the ruined stone wall as a straight line in the west, and the bamboo that stands behind the rim in the 3D pictures. The map reads at once and nothing misleads. One blemish for compose: the darker edge of the ground is missing in the tips of a few bays."
d["new"]=[{"role":"compose","cell":"L-5/d4","box":[1545,660,1594,702],"ids":["floor-1"],"severity":"low","category":"design",
"title":"The floor is light at the wall in the tips of narrow bays",
"text":"Natural ground is darkest at the wall and gets lighter inward (F-01). In the tips of the narrow bays it is the other way round: about 10 px from the line the floor at (1575, 684) is #e9c884, nearly the plain floor colour, while farther in at (1530, 690) it is #e5c17b. That leaves a soft light spot on ground that has no such change. Along the south rim the edge is right: #e3be75 beside the line. Right would be the dark edge following the line round the tip too, only narrower. Also in: L-12 (1580, 1498), and more faintly D-9 (500, 1165)."}]
json.dump(d,open(p,'w'),indent=1)
