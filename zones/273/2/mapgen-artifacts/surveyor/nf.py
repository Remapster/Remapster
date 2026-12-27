import json
t=json.load(open('scratch/trim-r3.json'))
nf={"op":"notfloor","names":["ic_rote_*","rote_*"],"why":"roots that hang on the rock walls and across the ways overhead: nobody walks on them"}
t['trims'][0]['ops'].insert(0,nf)
json.dump(t,open('scratch/nf.json','w'),indent=1)
