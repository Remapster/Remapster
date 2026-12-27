import numpy as np, re, shutil, math
from lxml import etree
from scipy import ndimage as ni
from PIL import Image, ImageDraw
from shapely.geometry import Polygon, LineString, Point, MultiPolygon, MultiLineString
from shapely.ops import unary_union, linemerge, nearest_points
X0,Y0,S=736,540,4
r=np.load('scratch/rgb.npy').astype(float); H=np.load('scratch/H.npy'); sand=np.load('scratch/sand.npy')
def disk(k): y,x=np.ogrid[-k:k+1,-k:k+1]; return x*x+y*y<=k*k+1
v=ni.gaussian_filter(r.mean(2),1.5); sat=r.max(2)-r.min(2)
yy,xx=np.mgrid[0:H.shape[0],0:H.shape[1]]; px=X0+xx/S; py=Y0+yy/S
Hs=ni.gaussian_filter(np.where(np.isnan(H),-20,H),2)
beach=(py>1138)&(py<1206)&(px>1040)&(px<1140)&(Hs>-5.5)&(v>196)&(sat<16)
m=sand|beach
m=ni.binary_opening(ni.binary_closing(m,disk(11)),disk(7))
ROCK=[(903,664),(919,825),(1159,887),(1062,1048),(1177,1015),(857,1191),(1001,1078)]
gr=ni.binary_opening(sat>25,disk(2)); gl,_=ni.label(gr); RP=[]
for x,y in ROCK:
    d=np.hypot(px-x,py-y); q=(d<8)&~sand; ql,_=ni.label(gr&(d<8)); k=np.bincount(ql[ql>0]).argmax() if ql.any() else 0
    g=ql==k; cy,cx=ni.center_of_mass(g); cx=X0+cx/S; cy=Y0+cy/S; rad=math.sqrt(g.sum()[path])+1.2; rad=min(max(rad,3.5),5.5)
    print('rock',x,y,'->',round(cx,1),round(cy,1),'r',round(rad,1)); RP.append((cx,cy,rad))
    m|=np.hypot(px-cx,py-cy)<rad+2
m=ni.binary_opening(m,disk(6))
l,_=ni.label(m)
at=lambda x,y:l[int((y-Y0)*S),int((x-X0)*S)]
def contours(mask):
    # pixel-edge polygons through run-length union, smoothed
    from shapely.geometry import box
    rows=[]
    for j in range(mask.shape[0]):
        d=np.diff(np.r_[0,mask[j].astype(int),0]); a=np.nonzero(d==1)[0]; b=np.nonzero(d==-1)[0]
        rows+=[box(X0+p/S,Y0+j/S,X0+q/S,Y0+(j+1)/S) for p,q in zip(a,b)]
    return unary_union(rows)
def rnd(ring,tol):
    c=np.array(ring.coords)[:-1]
    n=int(ring.length*2); t=[ring.interpolate(i/n,normalized=True) for i in range(n)]
    c=np.array([(p.x,p.y) for p in t]); c=ni.gaussian_filter1d(c,1.6,axis=0,mode='wrap')
    # split opposite points so that simplify is even
    k=n//2; a=LineString(c[:k+1]).simplify(tol); b=LineString(np.r_[c[k:],c[:1]]).simplify(tol)
    q=[tuple(map(round,p)) for p in list(a.coords)+list(b.coords)[1:-1]]
    o=[q[0]]; [o.append(p) for p in q[1:] if p!=o[-1]]
    P=Polygon(o); 
    return P if P.is_valid else P.buffer(0)
def field(x,y,minhole=9):
    P=contours(l==at(x,y)); P=max(P.geoms,key=lambda g:g.area) if hasattr(P,'geoms') else P
    ext=rnd(P.exterior,.7); hs=[]
    for i in P.interiors:
        A=Polygon(i).area
        c=Polygon(i).centroid
        a=[int((c.y-Y0)*S),int((c.x-X0)*S)]
        green=(sat[a[0]-8:a[0]+8,a[1]-8:a[1]+8]>25).mean()
        print('hole',round(c.x),round(c.y),'area',round(A,1),'green',round(green,2),'h',round(float(H[a[0],a[1]]),1))
        if A>=minhole and green>.5 and not any(math.hypot(c.x-X,c.y-Y)<5 for X,Y,_ in RP): hs.append((A,c,rnd(i,.6 if A<300 else .7)))
    return ext,hs
nw,nwh=field(860,700); mainf,mh=field(960,960)
SKIP=[(866,681),(886,652),(869,1078),(879,1081),(1095,899),(1188,1005)]  # shrubs, house
def keep(h): return not any(math.hypot(h[1].x-x,h[1].y-y)<9 for x,y in SKIP)
nwh=[h for h in nwh if keep(h)]; mh=[h for h in mh if keep(h)]
T=dict(
 west=([(824,745),(819,748),(814,752),(807,754),(795,752),(786,753),(784,758),(784,772),(782,786),(784,800),(782,806),(773,813),(758,815),(752,818),(751,830),(752,842),(749,850),(752,864),(759,875),(772,881),(782,892),(783,905),(786,911),(797,913),(808,914),(816,911),(820,907),(825,903)],None),
 gales=([(794,634),(790,629),(785,624),(782,614),(783,604),(782,596),(787,591),(791,591),(797,591),(805,591),(812,586),(816,580),(816,575)],(791,591)),
 dead=([(903,680),(908,683),(913,686),(922,688),(942,688),(946,684),(945,676),(942,668),(937,662),(935,657)],None),
 gustav=([(1158,728),(1163,723),(1168,720),(1176,717),(1190,720),(1199,720),(1200,712),(1199,703),(1204,694),(1216,688),(1229,688),(1233,682),(1232,672),(1232,660),(1228,655),(1216,655),(1204,656),(1199,651),(1200,639)],(1232,672)),
 east=([(1223,1033),(1228,1038),(1233,1043),(1235,1050),(1233,1060),(1233,1070),(1238,1073),(1250,1072),(1264,1070),(1280,1072),(1286,1071),(1293,1064),(1296,1054),(1296,1044),(1302,1040),(1318,1039),(1330,1041),(1344,1040)],(1280,1072)),
 beach=([(1128,1173),(1134,1174),(1142,1178),(1151,1187),(1159,1192),(1166,1190),(1169,1180),(1171,1170),(1178,1167),(1192,1168),(1204,1170),(1216,1168),(1224,1170),(1231,1180),(1233,1192),(1236,1199),(1248,1200)],(1216,1168)),
 kuftal=([(889,1255),(885,1260),(880,1264),(870,1266),(858,1264),(850,1266),(848,1274),(849,1286),(847,1298),(849,1310),(848,1318),(843,1324),(832,1328)],(849,1286)))
allf=unary_union([nw,mainf])
def ip(c): 
    o=[]
    for p in c:
        q=(round(p[0]),round(p[1]))
        if not o or o[-1]!=q: o.append(q)
    return o
buf={k:LineString(c).buffer(5,cap_style='flat',join_style='round') for k,(c,e) in T.items()}
els=[]  # area, xml
ar=lambda k:'tunnels'
def dpoly(P): 
    return ' '.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in ip(R.coords)[:-1])+' Z' for R in [P.exterior,*P.interiors])
def pts(c): return 'M'+' L'.join(f'{x},{y}' for x,y in c)
mouth={}
for k,(c,e) in T.items():
    L=LineString(c); 
    ew=L.project(Point(e)) if e else None
    from shapely.ops import substring
    inner=substring(L,0,ew) if e else L
    ib=inner.buffer(5,cap_style='flat',join_style='round').simplify(.4)
    ib=max((g for g in getattr(ib.difference(allf),'geoms',[ib.difference(allf)])),key=lambda g:g.area)
    ib=Polygon(ip(ib.exterior.coords)).buffer(0)
    # floor runs 3 px under the field's edge: no seam
    fl=unary_union([ib,buf[k].intersection(ib.buffer(3)).intersection(allf)]).buffer(.01)
    fl=Polygon(max(getattr(fl,'geoms',[fl]),key=lambda g:g.area).exterior).simplify(.4)
    els.append(('tunnels',f'<path id="floor-{k}" class="rm-f-paper" data-layer="floor-L0" d="{dpoly(fl)}"/>'))
    caps=[Point(L.interpolate(ew)).buffer(6)] if e else []
    side=ib.exterior.difference(allf.buffer(1.0))
    if e:
        a,b=L.interpolate(ew-.5),L.interpolate(ew+.5); ang=math.atan2(b.y-a.y,b.x-a.x); p=L.interpolate(ew); n=(-math.sin(ang)*6,math.cos(ang)*6)
        side=side.difference(LineString([(p.x-n[0],p.y-n[1]),(p.x+n[0],p.y+n[1])]).buffer(1,cap_style='flat'))
    side=linemerge(side) if side.geom_type!='LineString' else side
    ss=sorted(getattr(side,'geoms',[side]),key=lambda g:-g.length)[:1 if k=='dead' else 2]
    for i,s in enumerate(ss):
        q=ip(s.coords)
        for J in (0,-1):
            P=Point(q[J]); 
            if P.distance(allf)<3:
                n=nearest_points(allf.boundary,P)[0]; q[J]=(round(n.x),round(n.y)); mouth.setdefault(k,[]).append(q[J])
        els.append(('tunnels',f'<path id="wall-{k}-{"ab"[i]}" class="rm-s-trail" data-layer="walls" d="{pts(q)}"/>'))
    if e:
        cx=substring(L,ew,L.length).buffer(5,cap_style='flat').simplify(.4)
        els.append(('tunnels',f'<path id="floor-{k}-way" class="rm-f-paper" data-layer="context" data-covered="yes" d="{dpoly(cx)}"/>'))
# traced lines
tr=[]
for p in etree.parse('walls.svg').iter('{http://www.w3.org/2000/svg}path'):
    c=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',p.get('d'))]
    if len(c)>1 and p.get('data-trace')=='field': tr.append((p.get('id'),LineString(c)))
used={}
def emit(area,c,extra='',maxd=8):
    ids=[]
    for a,b in zip(c,c[1:]):
        q=LineString([a,b]); M=q.interpolate(.5,normalized=True); best=min(tr,key=lambda t:t[1].distance(M)); ids.append(best[0] if best[1].distance(M)<maxd and best[1].length>12 else None)
    runs=[]
    for i,(a,b) in enumerate(zip(c,c[1:])):
        d=math.dist(a,b)
        if runs and (runs[-1][0]==ids[i]): runs[-1][1].append(b); runs[-1][2]+=d
        else: runs.append([ids[i],[a,b],d])
    ch=True
    while ch and len(runs)>1:
        ch=False; i=min(range(len(runs)),key=lambda i:runs[i][2])
        if runs[i][2]<24 or runs[i][0] is None:
            if runs[i][0] is None and runs[i][2]>=40:
                rest=[j for j in range(len(runs)) if runs[j][2]<24]
                if not rest: break
                i=rest[0]
            j=i-1 if i and (i==len(runs)-1 or runs[i-1][2]>runs[i+1][2]) else i+1
            a,b=min(i,j),max(i,j); runs[a]=[runs[j][0],runs[a][1]+runs[b][1][1:],runs[a][2]+runs[b][2]]; del runs[b]; ch=True
    for t,p,_ in runs:
        if t: 
            n=used.get(t,0); used[t]=n+1; i=t if not n else f'{t}.{n}'
        else: i='auto'
        els.append((area,f'<path id="{i}" class="rm-s-wall" data-layer="walls"{extra} d="{pts(p)}"/>'))
cut=unary_union(list(buf.values()))
def outline(area,F):
    ring=[tuple(map(round,p)) for p in F.exterior.coords]
    R=LineString(ring); ms=[m for k,q in mouth.items() for m in q if Point(m).distance(F.boundary)<1.5]
    parts=R.difference(cut.buffer(-.3)); parts=linemerge(parts) if parts.geom_type!='LineString' else parts
    for g in getattr(parts,'geoms',[parts]):
        q=ip(g.coords)
        if g.length<6: print('short',q); continue
        if q[0]!=q[-1]:
            for J in (0,-1):
                n=min(ms,key=lambda m:math.dist(m,q[J])); print(area,'mouth end',q[J],n,round(math.dist(n,q[J]),1))
                if math.dist(n,q[J])<6: q[J]=n
        if area=='beach-coast': pass
        yield q
def shorepart(q):
    # split off the shore: points with y>1158 between the two cliffs
    return q
for X,Y,rad in RP:
    if abs(X-920)<4 and abs(Y-826)<4: continue
    bd=unary_union([nw.boundary,mainf.boundary]+[h[2].boundary for h in mh if h[0]>300])
    for _ in range(12):
        n=nearest_points(bd,Point(X,Y))[0]; d=n.distance(Point(X,Y))
        if d>=rad+4.2: break
        X+=(X-n.x)/d*.5; Y+=(Y-n.y)/d*.5
    print('rock at',round(X,1),round(Y,1),'clear',round(d-rad,1))
    P=Polygon([(round(X+rad*math.cos(a)*(1+.12*math.sin(3*a+X))),round(Y+rad*math.sin(a)*(1+.12*math.sin(3*a+X)))) for a in np.arange(0,2*math.pi,math.pi/4)])
    (nwh if nw.distance(Point(X,Y))<3 else mh).append((P.area,Point(X,Y),P))
for area,F,hs in (('north-west-field',nw,nwh),('main-field',mainf,mh)):
    G=F.difference(unary_union([h[2] for h in hs]))
    els.insert(0,(area,f'<path id="floor-{area}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{dpoly(G)}"/>'))
    for q in outline(area,F): emit(area,q)
    for A,c,P in hs:
        q=ip(P.exterior.coords)
        if A>300: emit(area,q)
        else:
            b=[t for t in tr if P.buffer(1).contains(t[1].centroid)and t[1].is_ring]
            i=b[0][0] if b else 'auto'
            els.append((area,f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{pts(q[:-1])} Z"/>'))
exec(open('scratch/extra.py').read())
ns='http://www.w3.org/2000/svg'
s=open('drawing.svg').read().replace('</svg>','')
n={'floor':0,'wall':0,'ledge':0}
order=['north-west-field','main-field','tunnels','coast']; names=dict(zip(order,['North-West Field','Main Field','Tunnels','Coast']))
for a in order:
    s+=f'<g id="{a}" data-name="{names[a]}">\n'
    for x,e in els:
        if x==a:
            e=re.sub(r'id="wall-[a-z]+-[ab]"','id="auto"',e)
            if re.search(r'id="floor-[a-z]',e): n['floor']+=1; e=re.sub(r'id="floor-[a-z-]+"',f'id="floor-{n["floor"]}"',e)
            if '"auto"' in e: n['wall']+=1; e=e.replace('"auto"',f'"wall-{n["wall"]}"')
            s+=e.replace(' fill-rule="evenodd"',' fill-rule="evenodd"')+'\n'
    s+='</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n'); etree.parse('out/drawing.svg')
print(len(els),mouth)
