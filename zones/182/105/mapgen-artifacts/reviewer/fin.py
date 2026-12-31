import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The ring of four platforms and its walkways is complete, joined and easy to follow; walls, stairs, pillars and towers stand where the data has them. All ends of ways are closed where the stone breaks off. One blemish is left: the sand patches have the colour of laid floor."
d['new']=[{"role":"cartographer","cell":"E-6/b2","box":[576,718,662,834],"ids":["floor-1"],"severity":"low","category":"design",
"title":"The sand patches have the colour of laid floor",
"text":"The texture shows sand on the paving here, about 85 by 115 px, but floor-1 covers it as laid floor. F-01 lets the floor colour follow the ground, and one map can have both. The handoff `sand` says that natural floor would read as holes in this zone's colours. I tried the colour #c3a57a on this patch and on the one in F-6 in a rough mock-up: with the trees and bushes on it, and no outline round it, it read as ground, not as a hole. Right would be the larger patches as rm-f-floor_field pieces cut out of floor-1, with an uneven edge and no wall line: this one, the one at the broken edge near (835, 750), and the one near (625, 1262). The small patches and the narrow strips can stay as they are. Also in: F-6, G-6, E-10. If the composed picture does read as holes, say so with a crop, and I accept it as it is."}]
d['coverage']['E-6']="Conflux spot at (684, 728) is open floor; pillar-1, trees and bush are right. The sand has the colour of laid floor: raised."
d['coverage']['E-10']="Broken south-west edge follows the end of the sand; tree-6 and bush-6 on it. The green mound of the 3D view is left out: the data has flat floor under it and no unseen wall round it."
json.dump(d,open(p,'w'),indent=1)
