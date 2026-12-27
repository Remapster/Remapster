import re
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import split
f='out/drawing.svg';s=open(f).read()
m=re.search(r'<path id="floor-1"[^>]*? d="([^"]*)"/>',s)
R=[[tuple(map(int,a)) for a in re.findall(r'(\d+),(\d+)',r)] for r in m[1].split('Z') if r.strip()]
g=[Polygon(R[0],R[1:])]
for c in ([(1044,1026),(1070,1026)],[(1152,1106),(1152,1130)],[(1134,1240),(1134,1264)],[(850,926),(850,952)]):
    n=[]
    for p in g: n+=list(split(p,LineString(c)).geoms)
    g=n
print([(round(p.area),[round(b) for b in p.bounds]) for p in g])
ps=lambda r:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.coords)[:-1])+' Z'
ids=['floor-1']+[f'floor-{i}' for i in range(5,20)]
new='\n'.join(f'<path id="{i}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(ps(r) for r in [p.exterior,*p.interiors])}"/>' for i,p in zip(ids,g))
open(f,'w').write(s.replace(m[0],new))
