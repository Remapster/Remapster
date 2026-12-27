import re,math,json,subprocess
from concurrent.futures import ThreadPoolExecutor
src=open('scratch/ledges.py').read()
L=re.findall(r"^\('(\S+)',\"([^\"]+)\"\)",src,re.M)
def job(a):
    x,y,nx,ny=a
    o=subprocess.run(['./mgpy','measure.py','profile',*(f'{k:.1f}' for k in (x-7*nx,y-7*ny,x+7*nx,y+7*ny)),'--n','14'],capture_output=True,text=True).stdout
    h=[]
    for l in o.splitlines():
        w=l.split()
        try: h.append(float(w[-1])) if len(w)==4 and w[0][0].isdigit() else 0
        except ValueError: h.append(None)
    d3=max([abs(h[i]-h[i+3]) for i in range(len(h)-3) if None not in (h[i],h[i+3])] or [-1])
    d1=max([abs(h[i]-h[i+1]) for i in range(len(h)-1) if None not in (h[i],h[i+1])] or [-1])
    return round(d3,1),round(d1,1)
for n,(a,p) in enumerate(L,1):
    p=[tuple(map(int,q.split(','))) for q in p.split()]
    S=[]
    for (x,y),(u,v) in zip(p,p[1:]):
        l=math.hypot(u-x,v-y); k=max(1,round(l/5))
        for i in range(k): f=(i+.5)/k; S.append((x+(u-x)*f,y+(v-y)*f,-(v-y)/l,(u-x)/l))
    with ThreadPoolExecutor(8) as ex: R=list(ex.map(job,S))
    print(n,' '.join(f'{x:.0f},{y:.0f}:{r[0]}/{r[1]}' for (x,y,_,_),r in zip(S,R)))
