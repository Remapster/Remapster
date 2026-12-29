# builds out/drawing.svg for 7/0 from the walkable floor, the heights, and the lists below
import sys,json,re;sys.path.insert(0,'.')
import numpy as np,shapely,measure
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from shapely.geometry import shape,box,Polygon,LineString,Point,MultiLineString
from shapely.ops import unary_union,linemerge
def polys(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>0]
def lines(g):
    if g.is_empty: return []
    g=linemerge(g) if g.geom_type in('MultiLineString','GeometryCollection') and g.geom_type!='LineString' else g
    return [l for l in getattr(g,'geoms',[g]) if l.geom_type=='LineString']
def rnd(g): return shapely.set_precision(g,1.0)
def fill(p): return Polygon(p.exterior)
feats=[shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties']['level']==0]
u=max(polys(unary_union(feats)),key=lambda p:p.area)
B=(540,720,1540,1340)
f,k,o=measure.heights('land',*B)
def comp(bx,pt):
    ff,kk,oo=measure.heights('land',*bx); lab,_=nd.label(np.isfinite(ff))
    ii=nd.distance_transform_edt(lab==0,return_indices=True)[1];y,x=int((pt[1]-oo[1])*kk),int((pt[0]-oo[0])*kk)
    m=lab==lab[ii[0][y,x],ii[1][y,x]]
    return max(polys(measure.mask_polygon(m,kk,oo)),key=lambda p:p.area)
# ---- plains
full=unary_union([fill(p) if False else p for p in [Polygon(u.exterior,[r for r in u.interiors if Polygon(r).area>400 and Polygon(r).intersects(box(740,770,1150,1290))])]])
R=4
CUT=[[(770,787),(781,797)],[(808,946),(808,962)],[(905,1121),(905,1135)],[(1110,1018),(1118,1015.5)],[(1077,1254),(1087,1256)]]
op=unary_union([q.buffer(-R).buffer(R) for q in polys(full.difference(unary_union([LineString(c).buffer(.05) for c in CUT])))])
def at(g,x,y): return next(p for p in polys(g) if p.contains(Point(x,y)))
def plain(x,y):
    p=Polygon(at(op,x,y).exterior); p=p.buffer(5).buffer(-5)
    return max(polys(rnd(p.simplify(1.6))),key=lambda q:q.area)
PW,PE=plain(700,930),plain(1200,1050); PW,PE=Polygon(PW.exterior),Polygon(PE.exterior)
P=PW.union(PE)
# ---- chasm
rimE=[(804,737),(815,738),(836,744),(850,755),(858,768),(861,787),(858,798),(863,812),(862,845),(861,870),(862,885),(860,905),(860,920),(858,929),(866,935),(882,931),(895,935),(901,943),(904,952),(913,957),(922,963),(925,975),(922,988),(930,998),(945,994),(960,997),(976,993),(992,997),(1008,994),(1024,999),(1040,1011),(1049,1024),(1054,1043),(1058,1060),(1055,1074),(1044,1083),(1032,1082),(1024,1081),(1018,1088),(1022,1104),(1017,1115),(1021,1125),(1022,1145),(1019,1158),(1021,1175),(1018,1190),(1022,1200),(1018,1216),(1010,1228),(999,1238),(985,1244),(972,1244)]
rimW=[(804,755),(816,754),(832,758),(841,766),(843,785),(842,800),(844,812),(840,832),(843,850),(842,870),(843,885),(841,900),(845,915),(841,930),(850,942),(865,950),(880,947),(888,951),(895,961),(905,972),(906,990),(918,1004),(928,1014),(944,1011),(960,1014),(976,1012),(992,1016),(1008,1012),(1024,1013),(1033,1019),(1038,1036),(1036,1054),(1028,1066),(1018,1067),(1003,1082),(1005,1098),(1002,1115),(1004,1130),(1001,1150),(1003,1165),(1001,1185),(1003,1200),(1002,1215),(994,1224),(984,1229),(972,1230)]
C=Polygon([(796,747)]+rimE+[(963,1237)]+rimW[::-1])
E_,W_=LineString(rimE),LineString(rimW)
def sec(l,b): return max(lines(l.intersection(box(*b))),key=lambda q:q.length)
LED=[sec(E_,(840,812.5,880,905)),sec(W_,(830,812.5,860,844)),sec(W_,(830,876.5,860,908)),
 sec(E_,(952,980,1001,1005)),sec(W_,(972.5,1005,1004,1020)),sec(E_,(1010,1112,1030,1203.5)),sec(W_,(990,1132.5,1010,1203.5))]
strip=unary_union([l.buffer(4,cap_style=2) for l in LED])
BR=[LineString(q) for q in ([(838,816),(866,816)],[(839,880),(865,880)],[(976,990),(976,1016)],[(998,1136),(1025,1136)],[(999,1200),(1025,1200)])]
bridges=unary_union([b.buffer(3.5,cap_style=2) for b in BR])
C2=C.union(strip)
pit=[max(polys(rnd(q.buffer(-.8).buffer(.8).simplify(1))),key=lambda z:z.area) for q in polys(C.difference(strip.union(bridges))) if q.area>40]
C2r=max(polys(rnd(C2.buffer(1).buffer(-1).simplify(.8))),key=lambda z:z.area)
way=C2r.difference(unary_union(pit)); way=unary_union([q for q in polys(rnd(way.buffer(-.9).buffer(1.2).intersection(way))) if q.area>25])
# ---- tunnels
x72=comp((898,800,942,858),(910,818)); x74=comp((990,850,1077.5,982.5),(1008,900)); x70=comp((903,1285,935,1312),(925,1297))
cuts=unary_union([LineString(c) for c in CUT])
W=unary_union([q for q in polys(full.difference(cuts.buffer(.05))) if not(q.contains(Point(700,930)) or q.contains(Point(1200,1050)))]+[q.buffer(-1.5).buffer(1.8) for q in(x72,x74,x70)]+[LineString([(918,1300),(911,1306),(906,1324)]).buffer(4.5,cap_style=2)])
MOUTH=[[(860,841),(873,843)],[(860,889),(873,893)],[(836,816),(846,816)],[(836,880),(846,880)],[(965,985),(967,997)],[(977,1010),(977,1022)],[(998,1136),(1008,1136)],[(1018,1126),(1030,1123)],[(998,1166),(1006,1165)],[(1018,1176),(1031,1174)],[(996,1200),(1006,1200)]]
T=W.buffer(.8).union(unary_union([LineString(c).buffer(4.5,cap_style=2) for c in MOUTH]))
T=T.difference(P.buffer(1.5)).difference(C2r.buffer(-2.5)).union(cuts.buffer(4,cap_style=2).intersection(full.buffer(.8))).union(unary_union([LineString(c).buffer(4,cap_style=2) for c in [[(778,783),(771,796)],[(899,1126),(911,1128)],[(1085,1249),(1081,1261)],[(1117,1022),(1112,1011)]]]))
T=unary_union([q for q in polys(T.buffer(1).buffer(-2.5).buffer(1.5)) if q.area>90])
T=rnd(T.simplify(1.2)).buffer(0)
T=unary_union([q for q in polys(T) if q.area>90])
ctx=[('z072',box(903,800,960,870)),('z074',box(980,840,1040,893)),('z070',box(890,1285,921,1330))]
con=[(n,max(polys(rnd(T.intersection(b))),key=lambda q:q.area)) for n,b in ctx]
Tin=T.difference(unary_union([b for _,b in ctx]))
Tin=unary_union([q for q in polys(Tin) if q.area>90])
# ---- rocks in the plains
lab,n=nd.label(~np.isfinite(f)); rocks=[]
TOR=box(1244,1018,1378,1182)
for i,s in enumerate(nd.find_objects(lab),1):
    if (lab[s]==i).sum()[path]<26: continue
    q=measure.mask_polygon(lab[s]==i,k,(o[0]+s[1].start/k,o[1]+s[0].start/k)); q=max(polys(q),key=lambda z:z.area)
    if q.area<2500 and q.within(P.buffer(-3)) and not q.intersects(TOR):
        rocks.append(max(polys(rnd(q.buffer(.7).simplify(1.1))),key=lambda z:z.area))
# ---- Parradamo Tor's cracks
cr=box(1284,1060,1340,1148); cracks=[]
for r in u.interiors:
    q=Polygon(r)
    if q.area>50 and q.within(cr): cracks.append(max(polys(rnd(q.buffer(1).simplify(.8))),key=lambda z:z.area))
# ---- ledges: the middle line of each long strip too steep to walk
def centre(poly,s=2):
    x0,y0,x1,y1=poly.bounds;x0-=1;y0-=1
    xs=np.arange(x0,x1+1,1/s);ys=np.arange(y0,y1+1,1/s);X,Y=np.meshgrid(xs,ys)
    m=shapely.contains_xy(poly,X,Y);d=nd.distance_transform_edt(m)
    lb,_=nd.label(m,np.ones((3,3)))
    if lb.max()==0:return None
    m=lb==np.bincount(lb[lb>0]).argmax(); ids=-np.ones(m.shape,int);ids[m]=np.arange(m.sum());n=m.sum()
    r,c,w=[],[],[]
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        a=ids[:m.shape[0]-dy, max(0,-dx):m.shape[1]-max(0,dx)];b=ids[dy:, max(0,dx):m.shape[1]-max(0,-dx)]
        ok=(a>=0)&(b>=0);r+=list(a[ok]);c+=list(b[ok])
    P_=np.argwhere(m);dd=d[m];r=np.array(r);c=np.array(c)
    ln=np.hypot(*(P_[r]-P_[c]).T);w=ln*(1+6/(dd[r]+dd[c]));G=coo_matrix((w,(r,c)),shape=(n,n)).tocsr()
    a=np.argmax(np.nan_to_num(dijkstra(G,False,0),posinf=-1));D,pr=dijkstra(G,False,a,return_predecessors=True)
    e=np.argmax(np.nan_to_num(D,posinf=-1));path=[e]
    while path[-1]!=a: path.append(pr[path[-1]])
    q=P_[path]
    return LineString([(xs[j],ys[i]) for i,j in q]) if len(q)>1 else None
steep=P.buffer(-4).difference(u.buffer(.01)).difference(unary_union(rocks+cracks).buffer(2.5))
steep=steep.buffer(-.3).buffer(1.5).buffer(-1.2)
ledges=[]
def unhook(l):
    c=list(l.coords)
    for _ in range(4):
        for side_ in(0,1):
            c=c[::-1]
            if len(c)>2:
                a,b,d=map(np.array,c[:3]);v,w=a-b,d-b
                if np.hypot(*v)<8 and v@w>-.35*np.hypot(*v)*np.hypot(*w): c=c[1:]
    return LineString(c)
for q in polys(steep):
    tor=TOR.contains(q.centroid)
    if q.length/2<(15 if tor else 19): continue
    l=centre(Polygon(q.exterior))
    if l is None: continue
    l=rnd(l.simplify(1.6))
    for l in map(unhook,lines(l)):
        if l.length>=(13 if tor else 17): ledges.append((tor,l))
# ---- arches north of the mounds
g=np.where(np.isfinite(f),f,np.nan)
s=int(k);h=np.nanmedian(g.reshape(g.shape[0]//s,s,g.shape[1]//s,s).swapaxes(1,2).reshape(g.shape[0]//s,g.shape[1]//s,-1),axis=2)
YY,XX=np.mgrid[0:h.shape[0],0:h.shape[1]];inP=shapely.contains_xy(P.buffer(-2),XX+B[0]+.5,YY+B[1]+.5)
idx=nd.distance_transform_edt(~(inP&np.isfinite(h)),return_indices=True)[1];hf=h[idx[0],idx[1]]
th=hf-nd.gaussian_filter(nd.grey_opening(hf,(55,55)),8)
m=nd.binary_opening((th>2.8)&inP&~shapely.contains_xy(TOR.buffer(6),XX+B[0],YY+B[1]),np.ones((5,5)))
lab,n=nd.label(m);arch=[]
allL=unary_union([l for _,l in ledges]+[q.exterior for q in rocks])
for i in range(1,n+1):
    c=lab==i
    if c.sum()<110: continue
    cs=np.nonzero(c.any(0))[0];top=c[:,cs].argmax(0).astype(float)
    cut=[0]+[j+1 for j in range(len(cs)-1) if abs(top[j+1]-top[j])>5]+[len(cs)]
    for a,b in zip(cut,cut[1:]):
        if b-a<13: continue
        for a2,b2 in ([(a,b)] if b-a<=46 else [(a,(a+b)//2-2),((a+b)//2+2,b)]):
            x=cs[a2:b2];y=top[a2:b2];w=x[-1]-x[0];mid=(x[0]+x[-1])/2;t=(x-mid)/(w/2)
            sl,ic=np.polyfit(t,y,1);bow=max(3.5,min(7,w*.2));sl=np.clip(sl,-5,5)
            tt=np.array([-1,-.6,0,.6,1]);yy=ic+sl*tt-bow*(1-tt**2)+bow*.4
            l=LineString([(round(B[0]+mid+q*w/2),round(B[1]+v)) for q,v in zip(tt,yy)])
            if l.intersection(allL.buffer(4)).length<.3*l.length and l.within(P.buffer(-6)) and not any(l.distance(z)<5 for z in arch): arch.append(l)
# ---- write
src=open('walls.svg').read();tr=[]
for m_ in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',src):
    pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m_[2])]
    if len(pts)>1: tr.append((m_[1],LineString(pts)))
used=set();cnt={}
def tid(l,kind):
    best=max(((t.intersection(l.buffer(3)).length,i) for i,t in tr if i not in used),default=(0,''))
    if best[0]>=8: used.add(best[1]);return best[1].replace('wall',kind) 
    cnt[kind]=cnt.get(kind,0)+1;return f'{kind}-{cnt[kind]}'
fm=lambda c:' L'.join(f'{round(x)},{round(y)}' for x,y in c)
def dl(l):
    c=[]
    for x,y in l.coords:
        q=(round(x),round(y))
        if not c or c[-1]!=q:c.append(q)
    return 'M'+fm(c)
def dp(p): return ' '.join('M'+fm(r.coords[:-1])+' Z' for r in [p.exterior,*p.interiors])
G={'tunnels':('Tunnels',[]),'west-plain':('West Plain',[]),'east-plain':('East Plain',[]),'parradamo-tor':('Parradamo Tor',[]),'chasm':('Attohwa Chasm',[])}
def add(a,kind,lay,cls,d,extra='',l=None):
    if l is not None:i=tid(l,kind)
    else:
        cnt[kind]=cnt.get(kind,0)+1;i=f'{kind}-{cnt[kind]}'
    G[a][1].append(f'<path id="{i}" class="{cls}" data-layer="{lay}"{extra} d="{d}"/>')
def side(l): return 'west-plain' if l.centroid.x<930 else 'east-plain'
for n,q in con: add('tunnels','floor','context','rm-f-paper',dp(q),f' data-exit="{n}"')
for q in polys(Tin): add('tunnels','floor','floor-L0','rm-f-paper',dp(q))
for q in polys(way): add('chasm','floor','floor-L0','rm-f-floor_field',dp(q))
solid=unary_union(rocks+cracks)
for a,p in(('west-plain',PW),('east-plain',PE)): add(a,'floor','floor-L0','rm-f-floor_field',' '.join(dp(z) for z in polys(p.difference(solid))))
Tall=T.buffer(.01)
for a,p in(('west-plain',PW),('east-plain',PE)):
    for l in lines(p.exterior.difference(Tall)):
        if l.length>4: add(a,'wall','walls','rm-s-wall',dl(l),l=l)
blk=P.union(C2r).buffer(.3)
for q in polys(Tin):
    for r in[q.exterior,*q.interiors]:
        for l in lines(r.difference(blk).difference(unary_union([z.buffer(.6) for _,z in con]))):
            if l.length>4: add('tunnels','wall','walls','rm-s-trail',dl(l),l=l)
for l in lines(C2r.exterior.difference(unary_union(pit).buffer(.6)).difference(Tall)):
    if l.length>4: add('chasm','wall','walls','rm-s-wall',dl(l),l=l)
for q in pit: add('chasm','wall','walls','rm-s-wall',dp(q),' data-pit="1"',l=q.exterior)
for c in([(857,871),(866,871)],[(998,1160),(1007,1160)],[(1015,1159),(1024,1159)]): add('chasm','ledge','walls','rm-s-wall','M'+fm(c))
add('tunnels','ledge','walls','rm-s-wall','M1067,982 L1076,982')
add('tunnels','wall','walls','rm-s-trail','M919,1161 L919,1174')
for q in cracks: add('parradamo-tor','wall','walls','rm-s-wall',dp(q),' data-pit="1"',l=q.exterior)
for q in rocks: add(side(q),'wall','walls','rm-s-wall',dp(q),l=q.exterior)
for t,l in ledges: add('parradamo-tor' if t else side(l),'ledge','walls','rm-s-wall',dl(l),l=l)
for l in arch: add(side(l),'ledge','slopes','rm-s-slope',dl(l))
s_=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
for i,(nm,e) in G.items(): s_+=f'<g id="{i}" data-name="{nm}">\n'+'\n'.join(e)+'\n</g>\n'
open('out/drawing.svg','w').write(s_+'</svg>\n')
print('plains',PW.area,PE.area,'tunnels',[round(q.area) for q in polys(Tin)],'pits',len(pit),'cracks',len(cracks),'rocks',len(rocks),'ledges',len(ledges),'arches',len(arch),'traced',len(used))
