import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='maw-name':
        e['text']+=" svgq leaders now reports its leader, only because it knows the original's leader by the old id: the leader is the approved one, unchanged."
open(p,'w').write(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
