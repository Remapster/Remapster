import re
from shapely.geometry import LineString, Polygon, box, Point
from shapely import affinity
from shapely.ops import unary_union
d=open('drawing.svg').read()
walls=[]
for m in re.finditer(r'<path id="(?:wall|ledge)[^>]* d="([^"]+)"',d):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[1])]
    if m[1].strip().endswith('Z'): p.append(p[0])
    walls.append(LineString(p))
W=unary_union(walls).buffer(1.5)
s=open('preview/map.svg').read()
trees=[]
for m in re.finditer(r'<use href="#rm-(wood-canopy-\w+|canopy)"[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"',s):
    k=4 if m[1]!='canopy' else 1
    trees.append((m[1],float(m[2])*k,float(m[3])*k,float(m[4])*k/60))
crown=Polygon([(5,28),(8,20),(14,13),(20,8),(32,6),(42,8),(48,15),(53,22),(54,28),(50,38),(40,42),(28,42),(16,40),(7,34)])
trunk=box(26,40,34,55)
T=unary_union([crown,trunk]).buffer(.8)
def put(x,y,k): # anchor foot
    return affinity.translate(affinity.scale(T,k,k,origin=(0,0)),x-30*k,y-54*k)
ex=[(t[0],t[1]+30*t[3],t[2]+54*t[3],t[3]) for t in trees]
near=[e for e in ex if 1020<e[1]<1185 and 980<e[2]<1165]
if __name__=='__main__':
    for e in near: print('%s foot %.0f,%.0f k %.2f'%e, 'wall gap %.1f'%put(*e[1:]).distance(W))
    E=unary_union([put(*e[1:]) for e in near])
    for name,b in (('I-8',(1112,1018,1170,1040)),('H-9',(1028,1108,1080,1152))):
        for k in (.52,.56,.6):
            r=[]
            for x in range(b[0],b[2]):
                for y in range(b[1],b[3]):
                    t=put(x,y,k)
                    r.append((round(t.distance(W),1),round(t.distance(E),1),x,y))
            r=[q for q in r if q[0]>=2.5]
            r.sort(reverse=True);print(name,k,len(r),r[:6],'x',sorted({q[2] for q in r}), 'y',sorted({q[3] for q in r}))
