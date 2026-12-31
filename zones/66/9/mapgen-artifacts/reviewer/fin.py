import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-8']+='; the sides of its deck cross the terrace way, raised'
d['coverage']['I-8']='bridge landing, corner planks and way to 66/10 clear; the east side of the hut deck crosses the terrace, raised with H-8'
d['summary']="The caves, both yards, the bridges, the pool and all five passages are drawn in their true shape and are open where people walk. The two ledges of the winding cave way and the hut are added, and the changed way in F-9 is kept. One blemish: the sides of the hut's deck look like bars across the terrace."
d['remarks']={"cartographer:winding-way-ledges-h9":"followed","decorator:hut-on-deck-h8":"followed"}
d['new']=[{"role":"decorator","cell":"H-8/d4","box":[1077,1055,1099,1067],"ids":["hut-deck"],"severity":"low","category":"readability",
"title":"The sides of the hut's deck look like bars across the terrace",
"text":"hut-deck has two short sides, at x 1079 and x 1097, that run from the terrace ledge to the front of the hut. They cross the whole terrace way, which is only about 7 px wide there, in solid brown and stronger than the edges of the corner planks beside them. Nothing shows that they belong to a deck overhead, so the way east to the corner planks looks shut. In the 3D view the deck stands on posts, well above the terrace, and the ground runs on under it. Right: the terrace reads as open from the yard's ramp to the planks at x 1100, with the deck's sides no stronger than the plank edges, or left out where they cross the terrace. Also in: I-8."}]
json.dump(d,open(p,'w'),indent=1)
