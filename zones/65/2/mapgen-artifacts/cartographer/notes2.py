import json,re
p='out/handoff.json'; h=json.load(open(p))
n=len(h); h=[e for e in h if e['id']!='one-tone']; assert len(h)==n-1
open(p,'w').write(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
p='out/report.md'; s=open(p).read()
s,a=re.subn(r'- F006, partly:.*\n','- F006: the tone points are set (main floor -45.4, highest -15). In the earlier run the floor still had one tone. In the preview of this run the climb in the northeast gets lighter step by step, with the same points and no change to the drawing for it, so the handoff one-tone is taken out. F008 is about the same.\n',s)
s,b=re.subn(r'- Whether compose can give the climb.*\n?','',s)
assert a==b==1
open(p,'w').write(s.rstrip()+'\n')
