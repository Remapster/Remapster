import re
from shapely.geometry import box
s=open('preview/map.svg').read()
G=[];M=[]
for t in re.findall(r'<use [^>]*href="#rm-(?:wood-)?bamboo[^>]*>',s):
    h=re.search(r'href="#rm-([^"]+)"',t)[1]; v=[4*float(re.search(rf' {k}="([\d.]+)"',t)[1]) for k in ('x','y','width','height')]
    i=re.search(r' id="([^"]+)"',t); f=re.search(r'translate\(([\d.]+)',t)
    x=v[0] if not f else 4*float(f[1])-v[0]-v[2]
    b=box(x,v[1],x+v[2],v[1]+v[3]); (M if not h.startswith('wood') else G).append((i and i[1],h,b))
print(len(G),len(M))
for i,h,b in M:
    print(i,h,[round(v) for v in b.bounds],'overlapped by',[(g[1],round(100*g[2].intersection(b).area/b.area)) for g in G if g[2].intersection(b).area>.25*b.area], 'own',[m[0] for m in M if m[2] is not b and m[2].intersection(b).area>.1*b.area])
