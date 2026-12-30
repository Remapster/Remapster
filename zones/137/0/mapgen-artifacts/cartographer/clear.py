import re
from shapely.geometry import Polygon,LineString
t=open('out/drawing.svg').read()
def g(i):
    s=re.search(r'id="%s"[^>]* d="([^"]*)"'%i,t).group(1);p=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',s)]
    return LineString(p+([p[0]] if 'Z' in s else []))
print('94-82',g('wall-94').distance(g('wall-82')),'94-23 shared',g('wall-94').intersection(g('wall-23')).length)
for n in range(52,63):
    p=Polygon(g('wall-%d'%n).coords);o=[]
    x0,y0,x1,y1=p.bounds
    for y in range(int(y0)+12,int(y1)-12,2):
        c=p.intersection(LineString([(0,y+.5),(2000,y+.5)]));o.append(round(c.bounds[2]-c.bounds[0],1))
    print(n,min(o),max(o))
