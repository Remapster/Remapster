import subprocess,re,sys,heapq
S=0.5
pts=[]
import json
def inside(u,v):
    return (213<=u<=229 and 255<=v<=319) or (229<=u<=261 and 255<=v<=303) or (261<=u<=277 and 223<=v<=287) or (277<=u<=293 and 223<=v<=255) or (293<=u<=325 and 223<=v<=239)
g=[(213+i*S,223+j*S) for i in range(225) for j in range(193) if inside(213+i*S,223+j*S)]
F={}
for k in range(0,len(g),3000):
    c=g[k:k+3000]
    o=subprocess.run(["./mg","extract","probe","264/3","--trim","weald","--r","0.1","--at"]+[str(x) for p in c for x in p],capture_output=True,text=True).stdout
    for l in o.splitlines():
        m=re.match(r"([\d.]+) ([\d.]+) \| (.*?) \| ",l)
        if m:
            t=m[3]; hs=[]
            for a in re.finditer(r"(-?\d+\.\d+)(?: to (-?\d+\.\d+))?",t):
                lo=float(a[1]);hi=float(a[2] or a[1]);hs.append((lo+hi)/2)
            F[(float(m[1]),float(m[2]))]=hs
print(len(g),len(F))
json.dump([[k,v] for k,v in F.items()],open("scratch/heights.json","w"))
