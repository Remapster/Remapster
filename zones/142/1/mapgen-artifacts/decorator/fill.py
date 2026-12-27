import re,math,subprocess
from shapely.geometry import Polygon,Point
s=open('drawing.svg').read()
for g,b in re.findall(r'<g id="([^"]+)"[^>]*>(.*?)</g>',s,re.S):
    for i,d in re.findall(r'<path id="ledge-(\d+)"[^>]* d="([^"]+)"',b):
        if int(i)<12: continue
        P=Polygon([tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)])
        q=P.buffer(-1.5,join_style=2); out=[]
        for x,y in list(q.exterior.coords)[:-1]:
            c=[(a,e) for a in range(int(x)-2,int(x)+4) for e in range(int(y)-2,int(y)+4) if P.contains(Point(a,e)) and P.exterior.distance(Point(a,e))>=1.2]
            p=min(c,key=lambda p:math.dist(p,(x,y)))
            if p not in out: out.append(p)
        Q=Polygon(out); print(g,i,P.area,Q.area,Q.is_valid,out)
        e='<path id="rock-%s" data-layer="decorations" class="rm-f-rock" d="M%s Z"/>'%(i,' L'.join('%d,%d'%p for p in out))
        r=subprocess.run(['./mgpy','svgq.py','add',g,e],capture_output=True,text=True); print(r.stdout[-200:],r.stderr[-300:])
