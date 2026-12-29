import re
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1"[^>]*? d="([^"]*)"',s).group(1)
for i,p in enumerate(d.split('Z')):
    q=[tuple(map(int,m)) for m in re.findall(r'(-?\d+),(-?\d+)',p)]
    if not q: continue
    xs=[a for a,b in q]; ys=[b for a,b in q]
    print(i,len(q),min(xs),min(ys),max(xs),max(ys), q if len(q)<14 else '')
    for n,b in dict(J=(1236,370,1330,560),C=(340,1745,460,1880),L=(1480,470,1560,585),G=(850,1265,900,1285)).items():
        h=[(k,a) for k,a in enumerate(q) if b[0]<=a[0]<=b[2] and b[1]<=a[1]<=b[3]]
        if h: print(' ',n,h)
for i in ('wall-2','wall-964'): print(re.search(rf'id="{i}"[^>]*? d="([^"]{{0,200}})',s).group(1), re.search(rf'id="{i}"[^>]*? d="[^"]*?([^"]{{0,80}})"',s).group(1))
