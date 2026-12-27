import math,subprocess,re
r=34
for t in ("turn-1","turn-5","turn-9"):
  pts=[(1024+r*math.cos(math.radians(a)),1024+r*math.sin(math.radians(a))) for a in range(-90,271,10)]
  args=[f"{v:.2f}" for p in pts for v in p]
  o=subprocess.run(["./mgpy","measure.py","at",*args,"--trim",t,"--json"],capture_output=True,text=True).stdout
  print(t,re.findall(r'"turn-\d":\s*([-\d.]+|null|none)',o))
