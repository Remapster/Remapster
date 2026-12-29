import json,subprocess
H={}
for x0 in range(988,1126,40):
  for y0 in range(852,940,40):
    r=subprocess.run(['./mgpy','measure.py','grid',*map(str,(x0,y0,x0+39,y0+39)),'--step','1'],capture_output=True,text=True).stdout.splitlines()
    us=None
    for l in r:
      t=l.split()
      if l.strip().startswith('v \\ u'): us=list(map(int,t[3:]))
      elif us and t and t[0].isdigit():
        for u,v in zip(us,t[1:]):
          if v!='-': H[u,int(t[0])]=float(v)
for y in range(854,938):
  s=''
  for x in range(990,1126):
    if (x,y) not in H: s+=' ';continue
    h=H[x,y]; m=max([abs(h-H[p]) for p in ((x+2,y),(x,y+2)) if p in H] or [0])
    s+='#' if m>=2 else '+' if m>=1.4 else '.'
  print(y,s)
