import json,re
t=json.load(open('out/trim.json'))
raw=open('scratch/terrain.json').read(); ids=json.loads(raw[raw.index('['):raw.rindex(']')+1])
ops=t['trims'][0]['ops']
ops[:]=[o for o in ops if o['op']!='keep']+[{"op":"keep","ids":ids,"why":"the ground, cliffs and terraces: the cut is for buildings only, and the game map draws both edges of the cliffs"}]
json.dump(t,open('out/trim.json','w'),indent=1)
