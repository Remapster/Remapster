import json
d=json.load(open('out/trim.json'))
b=d['trims'][1]
b['why']="the tunnels between the gorges, the cave mouths to Ordelle's Caves, a hollow in the rock and the ground under the edge of the Crag of Holla"
b['target']=[{"source":"main","box":x,"h":h} for x,h in [
 ([282,178,306.5,198],[-57,-26.8]),([306.5,189,318,198],[-57,-45]),([354,162,382,187],[-57,-50]),
 ([258,303,270,315],[-41,-30]),([196,221,206,231],[-25,-14]),([242,213,252,223],[-33,-23]),
 ([220,346,227,351],[-41,-30]),([281,210,286,217],[-12,-8]),([322,242,358,278],[-25,-23])]]
b['ops'][1]['above']=2.5
b['ops'][1]['why']="ground, tunnel roofs, rock and the overhang of the Crag of Holla, over the floor below"
json.dump(d,open('out/trim.json','w'),indent=1)
