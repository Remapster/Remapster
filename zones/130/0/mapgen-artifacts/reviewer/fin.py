import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All 60 basins are ponds now, each filled to its line, and nothing brown is left. The ways, islands, stairs and exits are as sound as in the last review, and the four outer islands have one light tone. The exits have coloured signs with a key; ten of the signs lie on a plinth, a low blemish for compose."
d['remarks']={"cartographer:hollows-with-water":"followed: all 60 closed lines are there without a pit mark, none has floor inside, each has a pond of exactly its shape in rm-f-pond, and nothing on the map is filled as a pit or hole"}
g=['north-west','north-east','east','west']
ids=[f'plinth-{a}-main-{n}' for a in g for n in(1,2)]+['plinth-south-terrace-w','plinth-south-terrace-e']
d['new']=[{"role":"compose","cell":"I-5/b3","box":[1123,649,1160,680],"ids":ids,"severity":"low","category":"readability",
"title":"Signs to Ve'Lugannon Palace lie on plinths",
"text":"The ten blue signs to Ve'Lugannon Palace each lie on a plinth that the decorator drew on the terrace. At the eight on the side groups a piece of the plinth's ring sticks out behind the sign, as a faint arc that reads as a smudge or as part of the sign; at the two on the south terrace only a trace of it is left. Right looks like: the sign clear of the plinth, or a plinth that is wholly covered not drawn at all, so that no arc shows. The sign must still stand at the end of its short way under the terrace. Also in: J-6, K-8, J-9, G-5, F-6, E-8, F-9, G-10, I-10."}]
d['changes']=[{"id":"F001","status":"fixed","why":"All four outer islands now have the same light tone: #f1d9a9 on floor-294, floor-297 and floor-303 and #f0d9a8 on floor-300, against #edd08e of the paper."},
{"id":"F006","status":"fixed","why":"The leader is no longer on the finished map: a sign stands at the exit and the key names the shrine. In labels.json its bends are at 1112,1075 and 1171,1118 as asked."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']))
