import json,re
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<g id="high-ledges"[^>]*>\s*</g>\n?','',s); print('empty group removed',n); open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='ledge-south-west-2':
        e.pop('meant',None); e['for']=["decorator","reviewer"]
        e['text']="High ledge at about 40 yalms that nobody reaches, between two cliffs. It is bare paper on purpose, like all other high ground here (F008, F-05); keep it free of floor colour. wall-15 stays at full strength, wall-38 pale."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F008","reply":"fixed","text":"floor-5 is gone, so the ledge is bare paper like the other high ground. wall-15, wall-38 and floor-1 are unchanged. The group high-ledges was empty after that and is gone too.","changed":["floor-5"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("round r0 of the regeneration run\n\nOne remark and one finding, both done.","rounds r0 and r1 of the regeneration run\n\nOne remark and two findings, all done.")
r=r.replace("\n## Done","- F008 (r1): floor-5, the narrow ledge at (886, 1252) to (951, 1276), is gone too. No high ground that nobody reaches has floor now.\n\n## Done",1)
r=re.sub(r"- floor-5, the narrow ledge[^\n]*decides\.\n","",r)
open('out/report.md','w').write(r)
