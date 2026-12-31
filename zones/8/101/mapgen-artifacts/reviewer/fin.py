import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena, its two necks, the two southern hollows and both tunnels are drawn as the height map has them, with every way open and the rim closed. The names are rightly none, and no wood stands round the gully. One blemish: the largest skeleton of the arena, on its north rim, is left out while three others are drawn."
d['remarks']={"decorator:wood-round-the-arena":"followed: there is no such wood. The 3D views from the arena and both hollows show bare rock cliffs all round, with a few single trees on ledges in the cliff of the arena; the rock stops people, not the trees. So nothing is to be drawn"}
d['coverage']['G-4']="rim closed at the foot of the cliff; the rib cage on the rock at (858,560) is not drawn, raised"
d['coverage']['F-5']="rim meets the ledge at (802,692), joined; the small bones at (812,584) are not drawn, named in the finding of G-4"
d['coverage']['G-6']="hillock closed with bare paper (F-05); the ledge ends rightly at (854,751): south of it the ground falls evenly from 2.8 to -0.7 yalms, a slope people walk up"
d['new']=[{"role":"decorator","cell":"G-4/b4","box":[832,550,888,570],"ids":["bones-arena"],"severity":"low","category":"missing",
"title":"The large rib cage on the arena's north rim is not drawn",
"text":"A fossil rib cage hangs on the rock face of the north rim: a spine of about six vertebrae from (834,556) to (884,556), with ribs that come down to about y 568. In the texture map it is the clearest skeleton of the arena, and in the 3D view from (860,600), yaw 0, it is the first thing a player sees there. bones-arena, bones-west and bones-south are drawn, all flatter than this one, and no handoff says why it is left out. Right would be one more shape in the same style as bones-arena, on the bare paper just north of the rim, moved up a few px so that no rib touches wall-1 (its line is at y 572 at x 854 and y 565 at x 883). Also in: F-5, where a small curved piece lies at (812,584); draw it too if it reads, or say in a handoff why not."}]
json.dump(d,open(p,'w'),indent=1)
