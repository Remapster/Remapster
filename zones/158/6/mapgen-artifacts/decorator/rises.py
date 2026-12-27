import subprocess,math,json,sys
a=[]
for d in range(0,360): 
    r=math.radians(d); a+=["%.2f"%(1024+42*math.sin(r)),"%.2f"%(1024-42*math.cos(r))]
for t in ("turn3","turn5"):
    o=subprocess.run(["./mgpy","measure.py","at","--json","--trim",t]+a,capture_output=True,text=True)
    open(f"scratch/{t}.json","w").write(o.stdout); print(o.stdout[:400],o.stderr[:300])
