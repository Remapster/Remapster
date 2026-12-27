import re,subprocess,math
o=subprocess.run(['./mgpy','measure.py','drops','0','0','2048','2048','--trim','all','--drawing'],capture_output=True,text=True).stdout
segs=[]
for d in re.findall(r'class="rm-s-wall"[^>]* d="([^"]+)"',open('drawing.svg').read()):
    p=[tuple(map(float,x.split(','))) for x in re.findall(r'[\d.]+,[\d.]+',d)]
    if 'Z' in d:p.append(p[0])
    segs+=zip(p,p[1:])
def dist(q):
    b=1e9
    for a,c in segs:
        dx,dy=c[0]-a[0],c[1]-a[1];L=dx*dx+dy*dy or 1
        t=max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/L))
        b=min(b,math.hypot(q[0]-a[0]-t*dx,q[1]-a[1]-t*dy))
    return b
r=[]
for l in o.splitlines():
    m=re.search(r'\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if m:
        a=list(map(int,m.groups()));r.append((max(dist(a[:2]),dist(a[2:])),l.strip()))
r.sort(reverse=True);print(len(r));print(*r[:25],sep='\n')
