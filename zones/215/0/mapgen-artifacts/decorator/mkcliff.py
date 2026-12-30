import sys; sys.path.insert(0,'scratch')
from top import *
from shapely.geometry import Polygon, LineString, box as B, MultiPolygon
from shapely.ops import linemerge
geoms=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>0]
gr=F['floor-200']
oldF=poly(C['cliff-faces'][1])
hills=unary_union([Polygon(r) for k,v in D.items() if k.startswith('wall-') and v[0]=='east-plain' for r in rings(v[1]) if 'Z' in v[1]]) if 0 else Polygon()
N=oldF.buffer(3).union(tor.buffer(2)).union(tor.convex_hull.intersection(tor.buffer(12)))
N=N.difference(gr).difference(tor)
N=unary_union([p for p in geoms(N.buffer(-.02).buffer(.02)) if p.area>.12 and p.distance(tor)<.05])
# leave out hills
W=unary_union([Polygon(r).buffer(1.5) for k,v in D.items() if k.startswith('wall-') for r in rings(v[1]) if len(r)>3 and Polygon(r).is_valid and Polygon(r).area<4000])
print('walls in N',N.intersection(W).area)
R=5; yy,xx=np.ogrid[-R:R+1,-R:R+1]; fp=(yy*yy+xx*xx)<=R*R
hi=nd.maximum_filter(np.where(fl,Zf,-999),footprint=fp); lo=nd.minimum_filter(np.where(fl,Zf,999),footprint=fp)
rng=np.where(hi>-999,hi-lo,0)
drop=[];keep=[]
big=unary_union([p for p in geoms(N) if p.area>8])
def adj(m):
    a=nd.binary_dilation(m,iterations=1)&fl
    return np.ptp(Zf[a]) if a.any() else 99
cracks=unary_union([poly(C[f'cliff-{i}'][1]).buffer(1) for i in range(2,7)])
for p in geoms(N):
    m=shapely.contains_xy(p.buffer(.13),u,v)&~fl
    r=np.percentile(rng[m],90) if m.any() else 0
    if p.area<4 and adj(m)<=3 and not p.intersects(cracks) and p.distance(big)>.5 and m.any() and lo[m].min()>8: drop.append(p)
    else: keep.append(p)
print('kept',len(keep),'slits dropped',len(drop),[[round(x) for x in p.bounds]+[round(p.area,1)] for p in drop][:40])
faces=unary_union(keep)
bay=B(1351,1126,1358,1144)
nar=faces.intersection(bay).difference(faces.buffer(-.6).buffer(.65))
drops=[]
for p in geoms(nar):
    m=shapely.contains_xy(p.buffer(.13),u,v)&~fl
    r=np.median(rng[m]) if m.any() else 0
    print('bay narrow',[round(x,1) for x in p.bounds],round(p.area,2),'range',round(float(r),2))
def steplines():
    seg=[]; a=.25
    th=np.abs(Zf[:,:-1]-Zf[:,1:])>1; near=nd.binary_dilation(T,iterations=1)
    for r,c in zip(*np.nonzero(th&fl[:,:-1]&fl[:,1:]&(T[:,:-1]|T[:,1:]))):
        x=o[0]+(c+1)*a; y=o[1]+r*a; seg.append(LineString([(x,y),(x,y+a)]))
    th=np.abs(Zf[:-1]-Zf[1:])>1
    for r,c in zip(*np.nonzero(th&fl[:-1]&fl[1:]&(T[:-1]|T[1:]))):
        x=o[0]+c*a; y=o[1]+(r+1)*a; seg.append(LineString([(x,y),(x+a,y)]))
    g=unary_union(seg).buffer(.13)
    return unary_union([p for p in geoms(g) if max(p.bounds[2]-p.bounds[0],p.bounds[3]-p.bounds[1])>=1.5]).simplify(.12).buffer(.12)
S=steplines()
PATHS=[LineString(q) for q in (
 [(1357.3,1128.9),(1356.5,1129.2),(1355.6,1130),(1354.4,1130.9),(1353.6,1131.6),(1353,1132.5),(1352.5,1133.5),(1352.2,1134.5),(1352.2,1136),(1352.2,1138),(1352.3,1139),(1352.8,1140),(1353.6,1141.1),(1354.7,1141.4),(1355,1142)],
 [(1374,1098),(1372,1096.8),(1371.1,1095.6),(1370.7,1094.4),(1370,1092),(1369,1089),(1369,1085)],
 [(1371,1103),(1369.5,1106),(1367.6,1107),(1366.5,1107.9),(1365,1109)])]
free=PATHS[0].buffer(.4).union(PATHS[1].buffer(.3)).union(PATHS[2].buffer(.3))
topin=[p for p in geoms(F['floor-301'].buffer(-3))]
print('path hits before: lines',[round(q.intersection(faces.intersection(tor.union(gr).buffer(.5)).union(S)).length,2) for q in PATHS])
rim=faces.difference(cracks)
S=unary_union([p for p in geoms(S) if not (Zf[min(703,int((p.centroid.y-1016)*4)),int((p.centroid.x-1240)*4)]>10 and p.distance(rim)>1.2)])
faces=faces.difference(free)
faces=unary_union([p for p in geoms(faces) if p.area>.12]); S=S.difference(free)
L=faces.intersection(tor.union(gr).buffer(.5))
lines=unary_union([p for p in geoms(L.union(S).difference(free)) if p.area>.1])
f0=PATHS[0].buffer(.4)
ring=f0.buffer(.4).difference(f0).intersection(gr).intersection(B(1350,1130.6,1356,1139.4)).difference(LineString([(1357,1128)]*2+[]) if 0 else Polygon())
print('bay outer line',ring.area,ring.bounds)
lines=unary_union([lines,ring])
print('path hits after',[round(q.intersection(lines).length,2) for q in PATHS])
if __name__=='__main__':
    print('faces',faces.area,'old',oldF.area,'lines',lines.area,'steps',S.area,len(geoms(S)))
    open('scratch/faces.wkt','w').write(faces.wkt); open('scratch/lines.wkt','w').write(lines.wkt); open('scratch/steps.wkt','w').write(S.wkt)
    im=np.zeros(Z.shape+(3,),np.uint8); 
    Zt=np.clip((Zf+25)/62,0,1)*4
    im=np.stack([np.interp(Zt,[0,1,2,3,4],c) for c in ([20,0,60,255,200],[40,190,220,210,30],[200,220,60,0,20])],-1).astype(np.uint8)
    im[~fl]=(190,190,190); im[shapely.contains_xy(faces,u,v)]=(235,225,210)
    im=np.array(Image.fromarray(im).resize((608*3,704*3),0))
    uu,vv=np.meshgrid(o[0]+(np.arange(608*3)+.5)/12,o[1]+(np.arange(704*3)+.5)/12)
    im[shapely.contains_xy(L,uu,vv)]=(0,0,0); im[shapely.contains_xy(S,uu,vv)]=(230,0,120)
    Image.fromarray(im).save('scratch/new.png')
    # zoom on the lowest-ledge
    x0,x1,y0,y1=[int((a-b)*12) for a,b in ((1346,1240),(1380,1240),(1072,1016),(1148,1016))]
    Image.fromarray(im[y0:y1,x0:x1]).resize(((x1-x0)*2,(y1-y0)*2),0).save('scratch/east.png')
