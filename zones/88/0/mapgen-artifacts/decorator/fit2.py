import re,math
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
def pts(d): return [tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',d)]
D=open('drawing.svg').read(); O=open('out/decor.svg').read()
W={}
for m in re.finditer(r'<path[^>]*>',D):
    s=m[0]
    if 'layer="walls' in s or 'slopes' in s:
        for i,sub in enumerate(re.findall(r'M[^M]*',re.search(r' d="([^"]*)',s)[1])):
            p=pts(sub)
            if len(p)>1:
                if 'Z' in sub: p.append(p[0])
                W[re.search(r'id="([^"]*)',s)[1]+f'/{i}']=LineString(p)
R=Polygon(pts(re.search(r'id="road.west"[^>]* d="([^"]*)',O)[1])).buffer(0)
N=Polygon(pts(re.search(r'id="road.north"[^>]* d="([^"]*)',O)[1])).buffer(0)
for name,x0,y0,s in (('i6',1154,774,.9),('f9-west',731,1122,.9),('h9',1022,1185,.95),('h9',1022,1185,.9),('e11',670,1382,.95)):
    c=[]
    for dx in range(-6,8):
        for dy in range(-6,24):
            x,y=x0+dx,y0+dy; b=unary_union([box(x-10*s,y-30*s,x+10*s,y-20*s),box(x-8*s,y-20*s,x+8*s,y-5*s),box(x-11.5*s,y-5*s,x+11.5*s,y+1*s)])
            # top (battlements) narrower than foot
            n=min((g.distance(b),k) for k,g in W.items()); r=min(R.distance(b),N.distance(b))
            c.append((min(n[0],r,5)-.15*math.hypot(dx,dy),round(n[0],1),n[1],round(r,1),x,y))
    for q in sorted(c,reverse=True)[:4]: print(name,s,q)
print(W['wall-t8305d/0'].wkt); print(R.contains(__import__('shapely').Point(749,1100)))
s=.9
c=[]
for x in range(1440,1500):
  for y in range(2230,2290):
    X,Y=x/2,y/2
    b=unary_union([box(X-9*s,Y-29*s,X+9*s,Y-21*s),box(X-7*s,Y-20*s,X+7*s,Y-5*s),box(X-11*s,Y-3*s,X+11*s,Y),box(X-7*s,Y-5*s,X+7*s,Y)])
    w=W['wall-t8305d/0'].distance(b);r=R.distance(b)
    c.append((min(w-2.5,r),round(w,1),round(r,1),X,Y))
for q in sorted(c,reverse=True)[:6]: print(q)
