import json
t=json.load(open('trim.json'));n=t['trims'][0];o=n['ops']
n['why']="the tunnels and chambers of the nest at ground level; in the middle chamber the ground under the shelf, ramp and north loft"
n['exclude']=[{"source":"main","box":[300,269.5,309.9,281.8],"h":[34.8,60]}]
W="middle chamber, "
def nf(b,h,w): return {"op":"notfloor","box":b,"h":h,"why":W+w}
new=[
 nf([297.5,278.6,308.2,289],[34.4,60],"south half: ledges high in the wall, goods on the deck, the wine press, and the south loft at 40, which only an upright ladder leads to; the way itself lies at 32 to 34"),
 nf([308.2,282,313.5,289],[34.4,60],"south-east part: ledges high in the wall; the ramp ends north of it"),
 nf([311.2,278.6,313.5,282],[34.4,60],"east of the ramp: ledges high in the wall"),
 nf([297.5,270,305.5,278.6],[34.4,39.4],"north-west part, under the loft: ledges in the wall, goods on the deck and the wine press"),
 nf([297.5,270,305.5,278.6],[40.6,60],"north-west part, over the loft: crates, jars and ledges in the wall; the loft itself lies at 40"),
]
n['ops']=o[:5]+new+o[7:]
i=next(i for i,x in enumerate(n['ops']) if 'north-west chamber' in x['why'])
n['ops'].insert(i+1,{"op":"notfloor","box":[199.8,231.7,204.3,236],"h":[34.6,60],"why":"north-west chamber: the foot of the barrel rack, furniture; the deck beside it is at 34.5"})
t['trims'].append({"name":"loft","why":"middle chamber, upper level: the end of the north-east tunnel, the rock shelf it comes out on, the ramp down to the ground, the north loft and the plank to the wine press",
 "target":[{"source":"main","box":[300,264,309.9,278.6],"h":[37.7,41.6]},{"source":"main","box":[309.9,264,314.5,276.4],"h":[36,41.6]},{"source":"main","box":[307.8,276.4,311.2,281.8],"h":[33,41.6]}],
 "ops":[{"op":"cut","above":1.5,"why":"the cave's ceiling and the walls that lean in over the edge of the way"}]})
n['ops']=[x for x in n['ops'] if x['op']!='keep']
for x in n['ops']:
  x['why']=x['why'].replace("ledges and holes high in the chamber wall and the tops of its boulders: sheer rock, nobody gets up there","ledges and holes high in the chamber wall, and barrel racks, lofts and goods that only upright ladders lead to: nobody gets up there")
json.dump(t,open('out/trim.json','w'),indent=1)
