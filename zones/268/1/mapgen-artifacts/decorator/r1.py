import json,re
p='out/decor.svg';s=open(p).read()
s,n=re.subn(r'\s*<use id="climb\.(?:west|east)"[^>]*/>','',s);print('removed',n)
open(p,'w').write(s)
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id']!='climb-signs']
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Both two-headed arrows are gone. The two ledges stand as the cartographer drew them, in full ink from wall to wall, with nothing over them. The handoff entry climb-signs is taken out too.","changed":["climb.west","climb.east"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';r=open(p).read()
r=r.replace("# Decorator, map 268/1, round r0\n\nThere were no remarks and no findings.","# Decorator, map 268/1, round r1\n\nThere were no remarks. F001: fixed, the two-headed arrows at the climbing walls are taken out.")
r=re.sub(r'- \*\*Climbing walls\*\*.*\n','- **Climbing walls**: no sign of ours; the two ledges stay as drawn, and the climbing markers stand beside them.\n',r)
r=re.sub(r'- The two-headed arrow is not.*\n','',r)
open(p,'w').write(r)
