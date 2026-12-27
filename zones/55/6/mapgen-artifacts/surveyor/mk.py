import json
d=json.load(open('out/trim.json'))
u=d['trims'][1]
u['target']=[{"source":"main","level":0,"box":b,"h":h} for b,h in [
 ([250,272.8,259,285.5],[0,10.7]),([202.3,260.8,211.7,270.1],[0,6.7]),
 ([277.6,262.2,287,280.4],[0,3.3]),([252,322.8,255.3,326.1],[0,3.3]),([229.4,264.5,232.8,266.7],[0,3.3])]]
u['ops']=[{"op":"cut","above":3,"why":"the cliffs and tree crowns over the ground, as in the atoll trim"},
 {"op":"drop","ids":["0:5845","0:1427","0:1421","0:1425","0:6580","0:1838"],"why":"the rocks that stand on the ground"},
 {"op":"drop","ids":["0:5871","0:6450","0:6451","0:3971","0:6386"],"why":"the scaffold between the two rocks, and the plank bridges, over the ground"}]
u["exclude"]=[{"source":"main","level":0,"box":[202.2,263.3,206.8,270.2],"h":[1.2,2.6]},{"source":"main","level":0,"box":[249.9,278.1,251.9,282.5],"h":[3.1,6.7]}]
json.dump(d,open('out/trim.json','w'),indent=1)
