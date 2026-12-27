import json
H=[e for e in json.load(open('out/handoff.json')) if e['id']!='south-west-ground']
t='With the stream cut out, the south-west ground of the west court is closed off in the drawing: by the bed on the west and north, and by the bank wall-31 beside the shelf at (835,982). The way round the east end of the stream leads to the ground north of that bank, not to this part. By the heights the banks of the bed are gentle, so people would cross the bed here, but the data has no walkable floor in it and it was not tried in the game. The bank is steep, about 2 yalm high.'
H.append({'id':'south-west-ground','for':['decorator','reviewer'],'meant':True,'text':t,'applies_to':{'box':[785,970,858,1060]}})
json.dump(H,open('out/handoff.json','w'),indent=1)
R=json.load(open('out/replies.json'))
R[0]['text']+=' One thing differs from the finding: the south-west ground of the west court is now closed off, by the bed and the bank wall-31. I left wall-31 as you asked and marked the spot as meant, see the handoff south-west-ground.'
json.dump(R,open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('## Unsure\n','## Unsure\n- How people get to the south-west ground of the west court. The stream and the bank wall-31 close it off in the drawing. The banks of the bed are gentle, so people may simply cross it, but the data has no walkable floor there.\n',1)
open('out/report.md','w').write(r)
