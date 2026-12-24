# every cypress: its overlap with the road, walls and other trees
import re,json,sys
from shapely.geometry import Polygon,LineString,Point
D=open('drawing.svg').read();S=open('out/decor.svg').read()
P=lambda d:[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
road=Polygon(P(re.search(r'id="road.main"[^>]* d="([^"]+)"',S).group(1))).buffer(0)
W=[(a,LineString(P(d))) for a,d in re.findall(r'<path id="((?:wall|ledge)[^"]*)"[^>]* d="([^"]+)"',D)]
def body(x,y,k):  # foot x,y; true outline of the stencil (tip 52.5 above the foot)
    q=[(14.6,54.4),(15,43.9),(9,43.6),(1.6,41),(7.2,30.8),(4.6,31),(10.4,20.8),(8,21),(13.4,11.8),(11.5,12),(16,2),(20.5,12),(18.6,11.8),(24,21),(21.6,20.8),(27.4,31),(24.8,30.8),(30.4,41),(23,43.6),(17,43.9),(17.4,54.4)]
    return Polygon([(x+(u-16)*k,y+(v-54)*k) for u,v in q])
T={}
for i,x,y,w in re.findall(r'<use id="cypress-(\d+)"[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"',S):
    k=float(w)/32;T[int(i)]=(float(x)+16*k,float(y)+54*k,k)
B={i:body(*t) for i,t in T.items()}
if __name__=='__main__':
    for i,b in B.items():
        r=road.distance(b);o=road.intersection(b).area
        w=[(a,round(l.distance(b),1)) for a,l in W if l.distance(b)<3]
        n=[(j,round(b.intersection(c).area)) for j,c in B.items() if j!=i and c.intersects(b)]
        print(i,tuple(round(v,2) for v in T[i]),f'road {r:.1f}',f'OVER {o:.0f}' if o else '',w or '',n or '')
