import re,sys
from shapely.geometry import LineString,Point,Polygon
from shapely.ops import unary_union,polygonize
s=open('drawing.svg').read()
ls=[]
for m in re.finditer(r'<path id="((?:wall|ledge)[^"]*)"[^>]*? d="([^"]*)"',s):
    p=[tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if m[2].strip().endswith('Z'): p.append(p[0])
    ls.append(LineString(p))
NE=eval(open('scratch/ne.txt').read()); SW=eval(open('scratch/sw.txt').read())
ls+=[LineString(NE),LineString(SW)]
F=[(0,0),(2048,0),(2048,2048),(0,2048),(0,0)]
ls.append(LineString(F))
for f in re.finditer(r'<path id="floor-(12|13|14|15|16|17|18|19|20|21)" [^>]*? d="([^"]*)"',s):
    p=[tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',f[2])]; ls.append(LineString(p+[p[0]]))
# snap near ends
faces=list(polygonize(unary_union(ls)))
seeds=[(300,300),(1070,742),(850,1090),(900,900),(1110,820),(1150,840),(1140,715),(950,960),(1120,690),]
sea=[];
for f in faces:
    if any(f.contains(Point(q)) for q in seeds): sea.append(f)
    print(round(f.area),[round(x) for x in f.bounds],[q for q in seeds if f.contains(Point(q))]) if f.area>25 else 0
br=[]
for f in re.finditer(r'<path id="floor-(1[4-9]|2[01])" [^>]*? d="([^"]*)"',s):
    p=[tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',f[2])]; br.append(Polygon(p).buffer(0))
u=unary_union(sea)
u=unary_union([u]+br).buffer(0)
d=''
for g in (u.geoms if hasattr(u,'geoms') else [u]):
    if g.area<4: continue
    for r in [g.exterior]+[i for i in g.interiors if Polygon(i).area>12]:
        c=[]
        for x,y in list(r.coords)[:-1]:
            t='%d,%d'%(round(x),round(y))
            if not c or c[-1]!=t: c.append(t)
        d+='M'+' L'.join(c)+' Z '
open('scratch/sea.d','w').write(d.strip()); print(len(d))
