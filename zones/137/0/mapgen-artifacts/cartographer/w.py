import re
from shapely.geometry import Polygon,LineString,Point
t=open('out/drawing.svg').read()
def d(i): return re.search(r'id="%s"[^>]* d="([^"]*)"'%i,t).group(1)
subs=[s for s in re.split(r'(?=M)',d('floor-1')) if s.strip()]
print(len(subs))
for s in subs:
    p=re.findall(r'(-?\d+),(-?\d+)',s); g=Polygon([(int(a),int(b)) for a,b in p]); print(len(p),[int(v) for v in g.bounds],g.is_valid,s[:400] if g.bounds[0]<700 and len(p)<60 else '')
for n in range(50,63):
    g=Polygon([tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',d('wall-%d'%n))])
    print(n,g.is_valid,g.bounds,round(g.area))
    x0,y0,x1,y1=map(int,g.bounds); r=[]
    for y in range(y0,y1,4):
        c=g.buffer(0).intersection(LineString([(0,y+.5),(2000,y+.5)]))
        if not c.is_empty: r.append((y,round(c.bounds[0],1),round(c.bounds[2]-c.bounds[0],1)))
    print('  ',r)
