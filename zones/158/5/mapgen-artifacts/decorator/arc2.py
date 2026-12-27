import math,subprocess,re
for r in (26,38):
  pts=[(1024+r*math.cos(math.radians(a/2)),1024+r*math.sin(math.radians(a/2))) for a in range(60,180)]
  args=[f"{v:.2f}" for p in pts for v in p]
  o=subprocess.run(["./mgpy","measure.py","at",*args,"--trim","turn-5","--json"],capture_output=True,text=True).stdout
  h=[float(x) for x in re.findall(r'"turn-5":\s*([-\d.]+)',o)]
  prev=None;out=[]
  for i,x in enumerate(h):
    if x!=prev: out.append(f"{30+i/2:.1f}:{x}")
    prev=x
  print(r,out)
