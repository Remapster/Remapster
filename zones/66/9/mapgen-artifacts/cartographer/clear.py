import re
from shapely.geometry import LineString, box, Polygon
t=open('out/drawing.svg').read()
L=[]
for m in re.finditer(r'<path id="([^"]+)"[^>]*data-layer="(walls|walls-hidden)"[^>]* d="([^"]+)"',t):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[3])]
    if m[3].strip().endswith('Z'): p.append(p[0])
    L.append((m[1],LineString(p)))
own={'wall-9','wall-10','wall-11','wall-14','wall-12','wall-13'}
for n,w,a,b in [('tree-1','wall-9',(918,895),(-11,20)),('tree-2','wall-10',(1153,897),(0,18)),('tree-3','wall-11',(1139,963),(9,4)),('tree-6','wall-14',(955,1217),(0,17))]:
    x,y=a[0]+b[0],a[1]+b[1]
    ring=Polygon([(x-4,y-4),(x+4,y-4),(x+4,y+4),(x-4,y+4)])
    # crown box as the finding gives it for tree-1: 13 px each side, 47 up
    crown=box(x-13,y-47,x+13,y+1)
    f=lambda g:sorted((round(g.distance(l),1),i) for i,l in L if i not in own)[:4]
    print(n,(x,y),'ring',f(ring)[:3],'crown box',f(crown))
