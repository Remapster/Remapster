import math,subprocess
Q=[(a,r) for a in range(0,360,12) for r in range(236,354,3)]
P=[]
for a,r in Q:
    t=math.radians(a);P+=["%.1f"%(1024+r*math.sin(t)),"%.1f"%(1228-r*math.cos(t))]
o=subprocess.run(["./mgpy","measure.py","at",*P,"--trim","hall"],capture_output=True,text=True).stdout.strip().split("\n")[-len(Q):]
last=None
for (a,r),l in zip(Q,o):
    h=l.split()[-1]
    if last is None or last[0]!=a: print("\n",a,h,end=" ")
    elif last[1]!=h: print(f"|{r}:{h}",end=" ")
    last=(a,h)
