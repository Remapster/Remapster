import json
d=json.load(open('out/trim.json'))
s,l,g=d['trims']
C=[365,180,435,236]; L=[140,65,225,209]
sub=lambda *n:[{"source":"sa%d"%i} for i in n]
l['target']=[{"source":"main"},{"source":"sub"}]
l['exclude']=[{"source":"main","box":L,"h":[-4.3,40]},{"source":"main","box":C,"h":[-1,40]}]+sub(350,351,355,359,361)
g['target']=[{"source":"main"},{"source":"sub"}]
g['exclude']=[s['exclude'][0],{"source":"main","box":C,"h":[-9,3]}]+sub(349,352,359,360)
l['why']+="; round these the map is as in the street trim"
g['why']+="; round it the map is as in the street trim"
json.dump(d,open('out/trim.json','w'),indent=1)
