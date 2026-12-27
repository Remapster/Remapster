import re, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import LineString, Polygon, Point
from shapely.ops import polygonize, unary_union
im=np.asarray(Image.open('scratch/tex/texture.marsh-610-560-1450-1440-x2.png').convert('RGB')).astype(float)
# track is brown: green minus red low, and brighter than mud
g=im[...,1]-im[...,0]; lum=im.sum(2)/3
print('mud/track/grass', [ (round(np.median(g[y-3:y+4,x-3:x+4]),1), round(np.median(lum[y-3:y+4,x-3:x+4]),1)) for x,y in [((950-610)*2,(700-560)*2),((1072-610)*2,(845-560)*2),((1160-610)*2,(780-560)*2)]])
score=nd.gaussian_filter(-g+0.5*np.minimum(lum,70),2.0)
A=lambda s:[(740+a/2,560+b/2) for a,b in s]
B=lambda s:[(740+a/2,980+b/2) for a,b in s]
C=lambda s:[(600+a/3,1180+b/3) for a,b in s]
raw={
'road.west':A([(200,333),(245,318),(290,315),(330,325),(345,350),(365,375),(400,385),(440,383),(465,395),(475,425),(500,445),(530,455),(540,485),(560,508),(600,515),(650,512),(662,505)]),
'road.north':A([(662,505),(665,475),(680,455),(715,440),(728,415),(735,392),(760,385),(820,385),(880,385),(910,385),(922,410),(930,440),(960,448),(1010,448),(1040,435),(1050,405),(1075,385),(1105,372),(1118,335),(1140,322),(1200,320),(1290,320),(1303,300),(1310,275),(1335,258),(1360,245),(1370,215),(1372,170),(1370,130)]),
'road.middle':A([(662,505),(665,560),(668,620),(660,680),(662,740),(680,765),(720,772),(770,770),(790,785),(795,830)])+B([(800,30),(820,50),(848,60),(855,90),(858,140),(870,175),(900,190),(945,205)]),
'road.south':B([(1235,175),(1242,215),(1238,290),(1240,340),(1230,368),(1190,378),(1110,378),(1065,385),(1050,410),(1052,450),(1045,480),(1020,500),(960,505),(880,508),(858,520),(855,550),(835,568),(780,568),(745,575),(725,605),(700,628),(650,632),(615,622),(600,590),(570,570),(545,555),(538,510),(540,465),(520,440),(470,438),(425,445),(410,470),(405,490),(380,500),(330,505),(290,512),(258,520)]),
'road.southwest':C([(588,325),(540,340),(480,352),(440,350),(400,350),(370,370),(358,405),(335,440),(290,455),(268,480),(265,520),(268,560),(255,610),(230,635),(190,642),(170,665),(165,700),(175,735)]),
}
def refine(pts):
    L=LineString(pts); n=int(L.length/3); s=np.linspace(0,L.length,n+1); off=np.arange(-8,8.01,.5)
    P=[];N=[];M=[]
    for t in s:
        p=L.interpolate(t);a=L.interpolate(max(0,t-3));b=L.interpolate(min(L.length,t+3))
        d=np.array([b.x-a.x,b.y-a.y]);d/=np.hypot(*d)+1e-9; nn=np.array([-d[1],d[0]])
        q=np.array([p.x,p.y])[None]+off[:,None]*nn; P.append((p.x,p.y));N.append(nn)
        M.append(nd.map_coordinates(score,[(q[:,1]-560)*2,(q[:,0]-610)*2],order=1))
    M=np.array(M); M=(M-M.mean())/M.std()
    # viterbi, smooth offset
    K=len(off); C=M[0]-.02*off**2; back=[]
    pen=.8*(off[:,None]-off[None])**2
    for i in range(1,len(M)):
        T=C[None]-pen; j=T.argmax(1); back.append(j); C=T.max(1)+M[i]-.02*off**2
    k=C.argmax(); ks=[k]
    for j in back[::-1]: k=j[k]; ks.append(k)
    o=off[ks[::-1]]
    return [tuple(np.array(P[i])+o[i]*N[i]) for i in range(len(P))]
W=8
J=None; lines={}
for k,v in raw.items():
    r=refine(v)
    lines[k]=r
J=np.mean([lines['road.west'][-1],lines['road.north'][0],lines['road.middle'][0]],0)
lines['road.west'][-1]=tuple(J);lines['road.north'][0]=tuple(J);lines['road.middle'][0]=tuple(J)
def smooth(p):
    p=np.array(p); q=nd.gaussian_filter1d(p,1.3,axis=0,mode='nearest'); q[0]=p[0];q[-1]=p[-1]
    return LineString(q).simplify(.8)
def d(poly): 
    f=lambda c:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(c)[:-1])+' Z'
    return ' '.join(f(c.coords) for c in [poly.exterior,*poly.interiors])
json.dump({k:list(smooth(v).coords) for k,v in lines.items()},open('scratch/roadlines.json','w'))
big=unary_union([smooth(lines[k]).buffer(W/2) for k in ['road.west','road.north','road.middle']]).simplify(.6)
out=[]
for i,p in (('road.north',big),('road.south',smooth(lines['road.south']).buffer(W/2).simplify(.6)),('road.southwest',smooth(lines['road.southwest']).buffer(W/2).simplify(.6))):
    print(i,p.geom_type,p.is_valid,len(p.exterior.coords))
    out.append(('marsh',f'<path id="{i}" data-layer="decorations" class="rm-f-road" d="{d(p)}"/>'))
# pools
dr=open('drawing.svg').read()
def subs(t):
    r=[]
    for m in re.findall(r'M[^M]*',t):
        pts=[tuple(map(float,x.split(','))) for x in re.findall(r'-?[\d.]+,-?[\d.]+',m)]
        if 'Z' in m: pts.append(pts[0])
        r.append(pts)
    return r
W_=[];F=[]
for m in re.findall(r'<path ([^>]*)/>',dr):
    t=re.search(r' d="([^"]*)"',m)[1]
    if 'data-layer="walls"' in m: W_+= [LineString(s) for s in subs(t)]
    if 'floor-L0' in m: F+=[LineString(s) for s in subs(t)]
walls=unary_union(W_); faces=list(polygonize(unary_union(W_+F)))
fl=unary_union(F)
for n,c in {'hoaxmarsh':(570,630),'rotmarsh':(670,1190),'luremarsh':(1250,925),'hexmarsh':(1220,1360),'outpost-pool':(1405,790)}.items():
    f=[p for p in faces if p.contains(Point(c))]; assert len(f)==1,(n,len(f)); f=f[0]
    e=f.exterior.difference(walls.buffer(.05))
    from shapely.ops import linemerge
    e=linemerge(e) if e.geom_type!='LineString' else e
    print(n,round(f.area/.64),'yalm2',f.bounds,e.geom_type,round(e.length))
    e=[g for g in (e.geoms if e.geom_type!='LineString' else [e]) if g.length>2]
    a='outpost' if n=='outpost-pool' and False else 'marsh'
    out.append((a,f'<path id="water.{n}" data-layer="water" class="rm-f-pond" d="{d(f)}"/>'))
    for i,g in enumerate(e):
        out.append((a,f'<path id="water.{n}-edge{i or ""}" data-layer="water" class="rm-s-water_edge" d="M'+' L'.join(f'{round(x)},{round(y)}' for x,y in g.coords)+'"/>'))
s=open('decor.svg').read()
for a in ('marsh','outpost'):
    s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+''.join(x+'\n' for b,x in out if b==a),s)
s=s
open('out/decor.svg','w').write(s)
