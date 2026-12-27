import math,subprocess,re
for t in ("turn-1","turn-5"):
 for r in (30,42):
  A=[60+i*0.5 for i in range(0,121)]
  args=[f"{v:.2f}" for a in A for v in (1024+r*math.cos(math.radians(a)),1024+r*math.sin(math.radians(a)))]
  o=subprocess.run(["./mgpy","measure.py","at",*args,"--trim",t,"--json"],capture_output=True,text=True).stdout
  h=[float(x) for x in re.findall(r'"turn-\d":\s*([-\d.]+)',o)]
  print(t,r,"levels",sorted(set(h)))
