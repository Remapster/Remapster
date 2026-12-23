import json
json.dump([{"id":"F007","reply":"fixed","text":"tree-18 stands 14 px further east, and floor shows from the junction into the way. tree-11 stands 24 px east and 7 px south: at 14 px east its crown still lay across the way just past the mouth. Now only its tip touches the way. Both trees are whole and keep their size.","changed":["tree-18","tree-11"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';t=open(p).read()
a=t.index('## Findings');b=t.index('## Drawn')
t=t[:a].replace('round r1','round r2')+"""## Findings
- F007: fixed. tree-18 stands 14 px further east, tree-11 24 px east and 7 px south, so floor shows into both narrow ways. Only the tip of tree-11 still touches its way.

"""+t[b:]
t=t.replace("All stand on the trunk holes","All but tree-11 and tree-18, moved off the ways beside them, stand on the trunk holes")
open(p,'w').write(t)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='trunks-on-walls': x['text']=x['text'].replace("Each stands on the trunk hole of the data,","Each stands on the trunk hole of the data, except tree-11 and tree-18, which are moved east to clear the ways beside them;").replace("; most of them on","; most of them stand on").replace("them; most of","them. Most of") 
json.dump(h,open('out/handoff.json','w'),indent=1)
