import re,subprocess
W=dict(re.findall(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()))
def pts(d): return [tuple(map(int,map(float,p))) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
def dp(p,t):
    if len(p)<3: return p
    (a,b),(c,e)=p[0],p[-1]; L=((c-a)**2+(e-b)**2)**.5
    ds=[abs((c-a)*(b-y)-(a-x)*(e-b))/L if L else ((x-a)**2+(y-b)**2)**.5 for x,y in p[1:-1]]
    m=max(ds); i=ds.index(m)+1
    return [p[0],p[-1]] if m<=t else dp(p[:i+1],t)[:-1]+dp(p[i:],t)
def ring(i):
    p=pts(W[i]); assert 'Z' in W[i].upper() or i=='wall-t186fa' or p[0]==p[-1],i
    if p[0]==p[-1]:p=p[:-1]
    return p
def simp(p,t=1.5):
    k=max(range(len(p)),key=lambda i:(p[i][0]-p[0][0])**2+(p[i][1]-p[0][1])**2)
    return dp(p[:k+1],t)[:-1]+dp(p[k:]+p[:1],t)[:-1]
D=lambda p,z='Z':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
A=[('west-island','West Island','414e4',['1a862','9bc0a']),('north-east-island','North-East Island','f151a',['69677']),
('middle-island','Middle Island','3d634',['71e46']),('south-west-island','South-West Island','cf8d4',['39acd']),
('south-east-island','South-East Island','a0d58',['186fa','a2fe3'])]
R={'west-island':['720,797 720,816','739,830 739,859','784,835 759,835 759,854 770,854','778,858 778,879','785,867 825,867','807,854 835,854','842,867 867,867','854,867 854,887',
 '480,755 480,762','480,774 480,781'],
'south-west-island':['992,GA 992,1274','992,1286 992,GB'],
'south-east-island':['1312,GA 1312,1274','1312,1286 1312,GB','1427,1088 1434,1088','1446,1088 1453,1088',
 '1219,1200 1243,1200','1253,1200 1270,1200','1238,1168 1238,1200','1238,1210 1238,1232','1226,1219 1238,1219',
 '1469,1232 1469,1295','1469,1245 1500,1245','1597,1322 1597,1340','1597,1345 1597,1392','1566,1373 1616,1373 1616,1334']}
def cross(p,x,yc):
    ys=[a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0]) for a,b in zip(p,p[1:]+p[:1]) if a[0]!=b[0] and min(a[0],b[0])<=x<=max(a[0],b[0])]
    return round(max(y for y in ys if y<yc)),round(min(y for y in ys if y>yc))
import sys
PIT=' data-pit="1"' if 'pit' in sys.argv else ''
out='';n=0
for g,name,o,hs in A:
    p=ring('wall-t'+o); opened=False
    if o=='a0d58':
        i=min(range(len(p)),key=lambda i:abs(p[i][0]-1424)+abs(p[i][1]-1097)); j=min(range(len(p)),key=lambda i:abs(p[i][0]-1457)+abs(p[i][1]-1101))
        a,b=(1427,1088),(1453,1088)
        if (j-i)%len(p)>(i-j)%len(p): i,j,a,b=j,i,b,a
        q=[b]+(p[j:]+p[:i+1] if j>i else p[j:i+1])+[a]
        p=dp(q,1.5); opened=True
    else: p=simp(p)
    gx={'414e4':(480,768),'cf8d4':(992,1280),'a0d58':(1312,1280)}.get(o)
    if gx: ga,gb=cross(ring('wall-t186fa') if o=='a0d58' else p,*gx); print(g,ga,gb)
    H=[(h,simp(ring('wall-t'+h))) for h in hs]
    print(g,len(p),[len(h) for _,h in H])
    out+=f'<g id="{g}" data-name="{name}">\n'
    n+=1; out+=f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{D(p)} {" ".join(D(h) for _,h in H)}"/>\n'
    if opened: out+='<path id="floor-90" class="rm-f-floor_field" data-layer="context" d="M1427,1088 L1427,1080 L1434,1070 L1437,1056 L1437,1044 L1430,1030 L1424,1018 L1424,1006 L1419,994 L1461,994 L1456,1006 L1455,1018 L1450,1030 L1446,1042 L1446,1056 L1450,1068 L1453,1080 L1453,1088Z"/>\n'
    out+=f'<path id="wall-t{o}" class="rm-s-wall" data-layer="walls" d="{D(p,"" if opened else "Z")}"/>\n'
    for h,q in H: out+=f'<path id="wall-t{h}" class="rm-s-wall" data-layer="walls"{PIT} d="{D(q)}"/>\n'
    for k,l in enumerate(R.get(g,[])):
        if gx: l=l.replace('GA',str(ga)).replace('GB',str(gb))
        if gx and g=='west-island': l=l.replace('480,755',f'480,{ga}').replace('480,781',f'480,{gb}')
        n+=1; out+=f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="M{" L".join(l.split())}"/>\n'
    out+='</g>\n'
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',out+'</svg>'))
