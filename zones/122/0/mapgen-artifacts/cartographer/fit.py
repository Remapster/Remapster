import json,numpy as np
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))['features']
r=[f for f in d if f['properties'].get('sub_area')==523]
H=[Polygon(h) for f in r for h in ((f['geometry']['coordinates'] if f['geometry']['type']=='Polygon' else sum(f['geometry']['coordinates'],[]))[1:])]
big=sorted([h for h in H if h.area>300],key=lambda h:-h.area)
for h in big: print(round(h.area),[round(v,1) for v in h.centroid.coords[0]])
A=[(626.6,602),(661,672),(638,695)]
def near(p): return min(big,key=lambda h:h.centroid.distance(__import__('shapely').geometry.Point(p)))
a=[near(p).centroid.coords[0] for p in ((627,606),(658,662),(637,697))]
b=[near(p).centroid.coords[0] for p in ((138,1200),(200,1220),(228,1196))]
# alcoves pairs
P={f['properties'].get('piece'):shape(f['geometry']).centroid.coords[0] for f in d if f['properties'].get('piece') is not None}
for i,j in((27,18),(20,22),(26,16),(28,23),(30,35),(37,34)): a.append(P[i]);b.append(P[j])
a=np.array(a);b=np.array(b);ca,cb=a.mean(0),b.mean(0)
U,S,V=np.linalg.svd((a-ca).T@(b-cb));D=np.diag([1,np.sign(-np.linalg.det(U@V))]);R=U@D@V;t=cb-ca@R
print('R',R.tolist(),'t',t.tolist());print(np.abs(a@R+t-b).round(1).tolist())
from math import cos,sin,atan2
from shapely.affinity import affine_transform
def rm(k): return [h for h in big][k]
hA=unary_union([h for h in big if h.centroid.y<900]+[shape(f['geometry']).buffer(0) for f in d if f['properties'].get('piece') in(27,20,26,30,37)])
hB=unary_union([h for h in big if h.centroid.y>900]+[shape(f['geometry']).buffer(0) for f in d if f['properties'].get('piece') in(18,22,16,35,34)])
def T(p):
    th,tx,ty=p; c,s=cos(th),sin(th); return [c,s,s,-c,tx,ty]
def cost(p): return affine_transform(hA,T(p)).symmetric_difference(hB).area
p=[atan2(.9759,.218),t[0],t[1]]; st=[.02,6,6]; best=cost(p)
while st[1]>.02:
    imp=False
    for i in range(3):
        for sg in(1,-1):
            q=list(p);q[i]+=sg*st[i]
            if i==0: # rotate about the hall centre
                cx,cy=500,680
                o=T(p);n=T(q);q[1]+=(o[0]-n[0])*cx+(o[1]-n[1])*cy;q[2]+=(o[2]-n[2])*cx+(o[3]-n[3])*cy
            c=cost(q)
            if c<best: p,best,imp=q,c,True
    if not imp: st=[v/2 for v in st]
print('affine',[round(v,5) for v in T(p)],'symdiff',round(best),'of',round(hB.area))
m=T(p);f=lambda x,y:(round(m[0]*x+m[1]*y+m[4],1),round(m[2]*x+m[3]*y+m[5],1))
for q in((340,869),(593,853),(557,1009),(608,967),(660,921),(698,776)): print(q,'->',f(*q))
