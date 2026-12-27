import re,math
segs=[]
for f in('drawing.svg','decor.svg'):
    for m in re.finditer(r'<path id="((?:wall|shore)[^"]*)"[^>]*?d="([^"]*)"',open(f).read()):
        p=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',m[2])]
        segs+=[(m[1],a,b) for a,b in zip(p,p[1:])]
def ds(q,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/((dx*dx+dy*dy) or 1)))
    return math.hypot(q[0]-a[0]-t*dx,q[1]-a[1]-t*dy)
n=0
for l in open('scratch/drops.txt'):
    m=re.search(r'\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if not m or 'yalm down' not in l: continue
    v=list(map(int,m.groups())); n+=1
    d,i=max(min((ds(q,a,b),i) for i,a,b in segs) for q in(v[:2],v[2:]))
    if d>14: print(round(d),i,l.strip())
print(n,'drops')
