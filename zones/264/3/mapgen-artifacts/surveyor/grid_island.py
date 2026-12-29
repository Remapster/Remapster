import subprocess,re,json,time
from concurrent.futures import ThreadPoolExecutor
S=0.25
g=[(221+i*S,263+j*S) for i in range(145) for j in range(77)]
def run(c):
    o=subprocess.run(["./mg","extract","probe","264/3","--trim","weald","--r","0.1","--json","--at"]+[str(x) for p in c for x in p],capture_output=True,text=True)
    if "|" not in o.stdout:
        o=subprocess.run(["./mg","extract","probe","264/3","--trim","weald","--r","0.1","--at"]+[str(x) for p in c for x in p],capture_output=True,text=True)
    return o.stdout
ch=[g[k::60] for k in range(60)]
t=time.time()
with ThreadPoolExecutor(6) as ex: outs=list(ex.map(run,ch))
F=[]
for o in outs:
    for l in o.splitlines():
        m=re.match(r"([\d.]+) ([\d.]+) \| (.*?) \| ",l)
        if m:
            hs=[((float(a[1])+float(a[2] or a[1]))/2) for a in re.finditer(r"(-?\d+\.\d+)(?: to (-?\d+\.\d+))?",m[3])]
            F.append([[float(m[1]),float(m[2])],hs])
json.dump(F,open("scratch/island.json","w"));print(len(g),len(F),round(time.time()-t))
