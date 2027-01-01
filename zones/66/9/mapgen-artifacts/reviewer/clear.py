import re,math
from shapely.geometry import LineString,Polygon
from shapely.affinity import translate
from shapely.ops import unary_union
s=open('drawing.svg').read()
tr={'tree-1':('wall-9',918,895),'tree-2':('wall-10',1153,897),'tree-3':('wall-11',1139,963),'tree-4':('wall-12',1023,974),'tree-5':('wall-13',1086,1020),'tree-6':('wall-14',955,1217)}
rings={v[0] for v in tr.values()}
L={}
for m in re.finditer(r'<path [^>]*>',s):
    t=m.group(0); i=re.search(r' id="([^"]+)"',t).group(1)
    if 'rm-s-' not in t or i in rings: continue
    for sub in re.split(r'(?=M)',re.search(r' d="([^"]+)"',t).group(1)):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if 'Z' in sub and p: p.append(p[0])
        if len(p)>1: L[i+'#%d'%len(L)]=LineString(p).buffer(1.5)
U=unary_union(list(L.values()))
def tree(k,f=True):
    c=[(16,2),(20.5,12),(18.6,11.8),(24,21),(21.6,20.8),(27.4,31),(24.8,30.8),(30.4,41),(23,43.5),(17,44),(17.4,54.5),(14.6,54.5),(15,44),(9,43.5),(1.6,41),(7.2,30.8),(4.6,31),(10.4,20.8),(8,21),(13.4,11.8),(11.5,12)]
    return Polygon([((x-16)*.9,(y-54)*.9) for x,y in c])
T=tree(0)
ringp=Polygon([(-4,-4),(4,-4),(4,4),(-4,4)])
for k,(r,x,y) in tr.items():
    now=translate(T,x,y)
    print(k,'over now:',[i.split('#')[0] for i,g in L.items() if g.intersects(now)])
    for gap in (1,2,3):
        best=sorted((math.hypot(dx,dy),x+dx,y+dy) for dx in range(-60,61) for dy in range(-60,61)
          if U.distance(translate(unary_union([T,ringp]),x+dx,y+dy))>=gap)[:1]
        print('  gap',gap,best)
