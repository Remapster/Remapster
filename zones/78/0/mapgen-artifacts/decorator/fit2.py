import re,math
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
from shapely import affinity
t=open('drawing.svg').read()
P=lambda d:[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
L=[(i,LineString(P(d))) for i,d in re.findall(r'id="((?:wall|ledge)-[^"]*)"[^>]*d="([^"]*)"',t)]
s=open('scratch/build.py').read()
K=.35
def rep(m):
    c,x,y,a=int(m[1]),float(m[2]),float(m[3]),int(m[4])
    W=unary_union([l for i,l in L if not(i.startswith('ledge') and len(l.coords)==2)])
    def sc(b,x,y):
        f=lambda g:affinity.rotate(affinity.translate(affinity.scale(g,K,K,origin=(44,21)),x-44,y-21),b,origin=(x,y))
        head=f(Polygon([(78,25.9),(54,11.4),(50.5,32.4)])); tail=f(LineString([(27.7,21),(56,21)]))
        return min(W.distance(head),4)+.6*min(W.distance(tail),3)
    r=max(((sc(b,x+dx,y+dy)-.03*abs(b-a)/5-.1*math.hypot(dx,dy),b,x+dx,y+dy) for b in range(a-50,a+51,5) for dx in(-1,0,1) for dy in(-1,0,1)))
    print(c,a,round(sc(a,x,y),1),'->',r)
    return '(%d,%s,%s,%d)'%(c,r[2],r[3],r[1])
pre,post=s.split('for c,x,y,a in ',1); line,rest=post.split('\n',1)
line=re.sub(r'\((\d+),([\d.]+),([\d.]+),(\d+)\)',rep,line)
open('scratch/build.py','w').write(pre+'for c,x,y,a in '+line+'\n'+rest)
import json
p='out/labels.json'; d=json.load(open(p)); e=d['labels'][0]
e['arrow'].update(gap=40,length=60); e['label']['offset']=[84,58]
e['note']+='; moved in so that the arrow starts at the end of the drawn way (E-05)'
json.dump(d,open(p,'w'),indent=2)
