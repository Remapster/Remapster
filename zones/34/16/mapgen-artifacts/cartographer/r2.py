import re
from shapely.geometry import Polygon
p='out/drawing.svg';s=open(p).read()
C=[('north-tower',1024,576),('west-tower',512,960),('east-tower',1536,960),('southwest-tower',768,1536),('southeast-tower',1280,1536)]
L=[(-6,-18),(-15,-18),(-18,-15),(-18,-6),(-13,-5),(-13,-9),(-9,-13),(-5,-13)]
n=116; ids=[]
for i,(a,cx,cy) in enumerate(C,1):
    lines=[];hol=''
    for k in range(4):
        q=[]
        for x,y in L:
            for _ in range(k): x,y=-y,x
            q.append((cx+x,cy+y))
        assert f'"wall-{n}"' not in s
        d=lambda r:'M'+' L'.join(f'{x},{y}' for x,y in r)+' Z'
        lines.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="{d(q)}"/>');ids.append(f'wall-{n}');n+=1
        hol+=(q,)[0] and ' '+d(q)
    m=re.search(rf'<path id="floor-{i}" [^>]*? d="([^"]*)"/>',s)
    sub=lambda t:[tuple(map(int,z.split(','))) for z in t.replace('M','').replace('Z','').replace('L','').split()]
    rings=[sub(t) for t in m.group(1).split('Z') if t.strip()]
    ccw=lambda r:Polygon(r).exterior.is_ccw
    if ccw(rings[0])==ccw(sub(lines and hol.split('Z')[0])):
        hol=''.join(' '+d(sub(t)[::-1]) for t in hol.split('Z') if t.strip())
    new=m.group(0).replace(m.group(1),m.group(1)+hol)
    s=s.replace(m.group(0),new)
    g=s.index(f'<g id="{a}"');e=s.index('</g>',g)
    s=s[:e]+'\n'.join(lines)+'\n'+s[e:]
open(p,'w').write(s)
print(ids, Polygon(L).area/1.6**2,'yalm2')
