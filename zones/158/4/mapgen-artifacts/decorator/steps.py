import math,subprocess,re,sys
for r in (30,42):
  pts=[];A=[i*0.75 for i in range(480)]
  for a in A:
    t=math.radians(a); pts+= ['%.2f'%(1024+r*math.sin(t)),'%.2f'%(1024-r*math.cos(t))]
  o=subprocess.run([sys.executable,'measure.py','at','--json','--trim','turn4',*pts],capture_output=True,text=True)
  if r==30: print(o.stdout[:300],o.stderr[:300])
  import json
  def nums(x):
    if isinstance(x,dict):
      if 'turn4' in x: return [x['turn4']]
      return sum((nums(v) for v in x.values()),[])
    if isinstance(x,list): return sum((nums(v) for v in x),[])
    return []
  h=nums(json.loads(o.stdout)); print(len(h))
  ch=[(a,h[i-1],h[i]) for i,a in enumerate(A) if i and isinstance(h[i],(int,float)) and abs(h[i]-h[i-1])>.1]
  print(r,len(ch),[(a,round(y-x,2)) for a,x,y in ch])
