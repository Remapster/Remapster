import json,re
from shapely.geometry import Polygon,box,LineString,Point
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
P=[Polygon(f['geometry']['coordinates'][0],f['geometry']['coordinates'][1:]).buffer(0) for f in d['features'] if f['properties']['piece']==0][0]
pond=Polygon([(714,1061),(714,1056),(716,1050),(716,1044),(719,1041),(726,1039),(730,1035),(735,1033),(740,1037),(743,1041),(746,1047),(753,1050),(753,1056),(741,1060),(725,1060)])
A=unary_union([P,pond])
A=A.buffer(2.2).buffer(-4.4).buffer(2.2)   # nooks and spikes go
A=max(getattr(A,'geoms',[A]),key=lambda g:g.area)
A=A.simplify(1.8)
def rnd(r):
    o=[]
    for x,y in r.coords[:-1]:
        p=(round(x),round(y))
        if not o or o[-1]!=p:o.append(p)
    return o
out=rnd(A.exterior); holes=[rnd(r) for r in A.interiors if Polygon(r).area>200]
def rot(r,p):
    i=min(range(len(r)),key=lambda i:(r[i][0]-p[0])**2+(r[i][1]-p[1])**2);return r[i:]+r[:i]
A=Polygon(out)
assert A.is_valid
XW,XE,CW,CE=836,1280,int(__import__('sys').argv[1]),int(__import__('sys').argv[2])
yW=(840,885); yE=(905,945)
# insert crossing points at the exit lines and the way's ends
def insert(r,x,ys):
    o=[]
    for a,b in zip(r,r[1:]+r[:1]):
        o.append(a)
        if (a[0]-x)*(b[0]-x)<0:
            y=a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
            if ys[0]<y<ys[1]: o.append((x,round(y)))
    return o
CB=CW-5; yC=(895,932)
for x,y in ((XW,yW),(CW,(845,862)),(CB,(862,885)),(XE,yE),(CE,yC)): out=insert(out,x,y)
def pts(x,ys): return sorted([p for p in out if p[0]==x and ys[0]<p[1]<ys[1]],key=lambda p:p[1])
print('lines',pts(XW,yW),pts(XE,yE),pts(CE,yC))
wt,wb=pts(XW,yW);et,eb=pts(XE,yE);cwt=pts(CW,(845,862))[-1];cwb=pts(CB,(862,885))[0];cet,ceb=pts(CE,yC)
def walk(a,b,avoid):
    for r in (out,out[::-1]):
        i=r.index(a);q=r[i:]+r[:i];s=q[:q.index(b)+1]
        if avoid not in s:return s
north=walk(wt,et,wb); south=walk(wb,eb,wt)
west=walk(wt,cwt,wb)+walk(cwb,wb,cwt); east=walk(et,cet,eb)+walk(ceb,eb,cet)
k=min((p for p in north if 940<p[0]<985 and 1040<p[1]<1065),key=lambda p:abs(p[0]-958)); i=north.index(k)
n1,n2=north[:i+1],north[i:]
# the bank of the pond joins the wall at both ends
ps=lambda r:'M'+' L'.join(f'{x},{y}' for x,y in r)
near=lambda p:min(south,key=lambda q:(q[0]-p[0])**2+(q[1]-p[1])**2)
a,b=near((714,1060)),near((747,1048))
bank=[a,(722,1058),(727,1053),(731,1053),(735,1056),(741,1056),(745,1053),b]
ia,ib=sorted((south.index(a),south.index(b)))
sfloor=south[:ia]+(bank if south[ia]==a else bank[::-1])+south[ib+1:]
floor=north+sfloor[::-1]
ids=['wall-t46c91','wall-t8ccb0','wall-t1099c','wall-t83174','wall-t808ca']
tr=open('walls.svg').read(); used={}
for h in holes:
    c=Polygon(h).centroid
    for t in ids:
        m=re.search(r'id="%s".*? d="([^"]*)"'%t,tr); q=[tuple(map(int,s)) for s in re.findall(r'(\d+),(\d+)',m[1])]
        if Polygon(q).buffer(0).contains(c): used[t]=h
assert len(used)==len(holes)==5
W=lambda i,p,z='':f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{ps(p)}{z}"/>'
g=[]
g.append('<g id="caves" data-name="Caves and tunnels">\n<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="'+ps(floor)+' Z '+' '.join(ps(h)+' Z' for h in holes)+'"/>\n'+W('wall-t9cbd8',n1)+'\n'+W('wall-tf38d5',n2)+'\n'+W('wall-t8f8df',south)+'\n'+'\n'.join(W(t,h,' Z') for t,h in used.items())+'\n</g>')
g.append('<g id="west-pond" data-name="West pond">\n'+W('wall-1',bank)+'\n</g>')
pl=[(1040,1104),(1072,1104),(1072,1136),(1040,1136)]
g.append('<g id="pit-platform" data-name="Pit platform">\n<path id="floor-2" class="rm-f-floor_built" data-layer="floor-L0" d="'+ps(pl)+' Z"/>\n</g>')
for k2,n,t,p in ((3,'exit-west','Way to Bhaflau Thickets, west',west),(4,'exit-east','Way to Bhaflau Thickets, east',east)):
    g.append(f'<g id="{n}" data-name="{t}">\n<path id="floor-{k2}" class="rm-f-floor_field" data-layer="context" data-covered="no" d="{ps(p)} Z"/>\n</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(g)+'\n</svg>'))
print(len(out),[len(h) for h in holes],'bank',a,b,'split',k)
