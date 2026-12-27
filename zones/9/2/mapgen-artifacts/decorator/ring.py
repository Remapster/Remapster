import math,subprocess
for t in ("upper","lower"):
  a=[]
  for d in range(0,360,6):
    r=math.radians(d); a+=[f"{1024+51*math.sin(r):.0f}",f"{1024-51*math.cos(r):.0f}"]
  print(t); print(subprocess.run(["./mgpy","measure.py","at",*a,"--trim",t],capture_output=True,text=True))
