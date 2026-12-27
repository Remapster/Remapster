s=open('scratch/draw.py').read()
s=s.replace('box(0,0,772,1030)','box(0,0,790,1030)').replace('box(772,0,1118,860)','box(790,0,1118,860)')
open('scratch/draw.py','w').write(s)
import json
h=json.load(open('out/handoff.json'))
for e in h:
  if e['id']=='one-way-mine-shaft': e['applies_to']={'box':[1236,770,1356,878]}
json.dump(h,open('out/handoff.json','w'),indent=1)
