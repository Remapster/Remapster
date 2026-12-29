import re,itertools
from shapely.geometry import LineString
from shapely.ops import polygonize,unary_union
S=open('drawing.svg').read();D=open('out/decor.svg').read()
skip={'wall-43','wall-44','wall-45','wall-46'}
bars={'north-gate':[(606,565,37,6),(661,565,37,6)],'northeast-gate':[(990,693,37,6),(1045,693,37,6)],
'west-gate':[(649,1034,6,37),(649,1089,6,37)],'southwest-gate':[(606,1589,37,6),(661,1589,37,6)],
'southeast-gate':[(990,1461,37,6),(1045,1461,37,6)]}
for g,body in re.findall(r'<g id="([^"]+)"[^>]*>\n(.*?)</g>',S,re.S):
    W=[]
    for i,d in re.findall(r'<path id="(wall-[^"]+)"[^>]* d="([^"]+)"',body):
        if i in skip: continue
        W.append([tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)])
    ends=[p for w in W for p in (w[0],w[-1])]
    c=[LineString(w) for w in W]; used=set()
    for a,b in sorted(itertools.combinations(range(len(ends)),2),key=lambda t:sum(abs(ends[t[0]][k]-ends[t[1]][k]) for k in(0,1))):
        p,q=ends[a],ends[b]
        if a in used or b in used or not(p[0]==q[0] or p[1]==q[1]): continue
        if sum(abs(p[k]-q[k]) for k in(0,1))>40: continue
        used|={a,b}; c.append(LineString([p,q]))
    P=list(polygonize(unary_union(c)))
    print(g,len(ends),len(used),[int(p.area) for p in P])
    P=unary_union(P).simplify(0)
    pts=list(P.exterior.coords)[:-1]
    x='<path id="water-%s" class="rm-f-water" data-layer="water" d="M%s Z"/>\n'%(g,' L'.join('%d,%d'%p for p in pts))
    for n,(a,b,w,h) in enumerate(bars.get(g,[]),1):
        x+='<rect id="gate-%s-%d" class="rm-f-ink" data-layer="landmarks" x="%d" y="%d" width="%d" height="%d"/>\n'%(g,n,a,b,w,h)
    D=re.sub(r'(<g id="%s"[^>]*>\n).*?(</g>)'%g,lambda m:m[1]+x+m[2],D,flags=re.S)
open('out/decor.svg','w').write(D)
