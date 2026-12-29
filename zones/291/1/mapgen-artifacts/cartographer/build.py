raise SystemExit('r0 only: out/drawing.svg was edited by hand since')
import json,math,random,re
from shapely.geometry import *
from shapely.ops import unary_union,substring
random.seed(291)
W=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']]
walk=W[0]; full=unary_union([Polygon(walk.exterior)]+W[1:])
def chaikin(p,n=2,closed=False):
    for _ in range(n):
        q=[] if closed else [p[0]]
        rng=range(len(p)) if closed else range(len(p)-1)
        for i in rng:
            a,b=p[i],p[(i+1)%len(p)]
            q+= [(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        if not closed: q.append(p[-1])
        p=q
    return p
R={
'a':[(798,619),(806,620),(811,624),(815,631),(816,640),(816,672),(813,678),(807,683),(800,684),(730,684),(725,687),(720,693),(720,703),(717,710),(711,715),(702,716),(693,718),(688,725),(688,780)],
'b1':[(794,972),(838,972),(845,975),(848,982),(848,1096)],
'b2':[(816,1128),(816,1150),(820,1158),(828,1163),(838,1164),(845,1169),(848,1178),(846,1187),(840,1195),(824,1197),(817,1203),(815,1212),(815,1220),(810,1226),(800,1228),(637,1228),(629,1230),(625,1236),(624,1247),(620,1255),(612,1260),(600,1261),(594,1266),(590,1274)],
'c':[(1310,592),(1302,592),(1297,600),(1296,608),(1290,616),(1280,619),(1270,621),(1264,629),(1263,640),(1263,740),(1265,745),(1271,748),(1285,748),(1293,752),(1296,760),(1296,825),(1293,835),(1286,843),(1275,844),(1268,848),(1264,856),(1264,925),(1266,934),(1274,939),(1318,940),(1325,944),(1328,952),(1328,960),(1332,968),(1340,972),(1349,973),(1357,979),(1360,987),(1360,1023),(1356,1031),(1348,1036),(1310,1036),(1300,1040),(1296,1048),(1296,1150),(1293,1159),(1285,1163),(1250,1164)],
'd':[(688,1618),(688,1560),(691,1552),(700,1548),(805,1548),(811,1551),(815,1560),(816,1567),(819,1575),(826,1580),(894,1580)]}
HW=5.5
ch={k:LineString(v).buffer(HW,cap_style=2,join_style=1) for k,v in R.items()}
pool=Polygon([(842,1088),(836,1096),(824,1098),(815,1107),(811,1120),(810,1138),(822,1138),(836,1136),(847,1133),(852,1122),(853,1088)])
ch['b']=unary_union([ch.pop('b1'),pool,ch.pop('b2')]).buffer(1).buffer(-1)
ends={'a':[(798,619),(688,780)],'b':[(794,972),(590,1274)],'c':[(1310,592),(1250,1164)],'d':[(688,1618),(894,1580)]}
channel=unary_union(list(ch.values()))
def fmt(p):
    o=[]
    for x,y in p:
        q=(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return o
def simp(p,t=.7):
    return fmt(LineString(p).simplify(t).coords) if len(p)>2 else fmt(p)
out={}   # area -> list of xml
def add(area,layer,cls,p,id=None,tag='polyline'):
    out.setdefault(area,[]).append((layer,cls,p,id,tag))
def pathd(poly):
    def ring(r): c=fmt(r.coords)[:-1]; return 'M'+' L'.join(f'{x} {y}' for x,y in c)+' Z'
    ps=poly.geoms if hasattr(poly,'geoms') else [poly]
    return ' '.join(ring(r) for p in ps for r in [p.exterior,*p.interiors])
# banks
bridges={'b1':(685,1219,691,1238),'b2':(839,1064,857,1071),'c':(1254,712,1273,719),'d':(781,1538,787,1557)}
H=3  # px added on each side of a bridge
br={}
for k,(x0,y0,x1,y1) in bridges.items():
    if x1-x0>y1-y0: br[k]=box(x0,round((y0+y1)/2)-5,x1,round((y0+y1)/2)+5)
    else: br[k]=box((x0+x1)//2-5,y0,(x0+x1)//2+5,y1)
allbr=unary_union(list(br.values()))
AR={'a':'northwest-river','b':'middle-river','c':'east-river','d':'south-river'}
chint={}
for k,poly in ch.items():
    ring=LineString(fmt(poly.simplify(.6).exterior.coords)); chint[k]=Polygon(ring.coords)
    cut=ring.difference(unary_union([Point(p).buffer(HW-.6) for p in ends[k]]+[Point(e).buffer(HW+1) for e in ends[k]]))
    from shapely.ops import linemerge
    g=linemerge(cut) if cut.geom_type!='LineString' else cut
    for side in (g.geoms if hasattr(g,'geoms') else [g]):
        if side.length<30: continue
        n=int(side.length//2); fl=[]
        for i in range(n+1):
            d=min(side.length,i*2); p=side.interpolate(d); q=side.interpolate(min(side.length,d+1)); o=side.interpolate(max(0,d-1))
            dx,dy=q.x-o.x,q.y-o.y; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
            if chint[k].contains(Point(p.x+nx*1.5,p.y+ny*1.5)): nx,ny=-nx,-ny
            s=LineString([(p.x-nx*3,p.y-ny*3),(p.x+nx*5,p.y+ny*5)])
            fl.append(s.length-s.intersection(walk).length>.7)
        # runs, short ones joined to the neighbours
        def runs(f):
            r=[]
            for i,v in enumerate(f):
                if r and r[-1][0]==v:r[-1][2]=i
                else:r.append([v,i,i])
            return r
        while True:
            r=runs(fl); s=[x for x in r if (x[2]-x[1]+1)*2<28]
            if len(r)<2 or not s: break
            x=min(s,key=lambda x:x[2]-x[1])
            for i in range(x[1],x[2]+1): fl[i]=not fl[i]
        for v,i,j in runs(fl):
            a,b=i*2,min(side.length,(j+1)*2)
            if j==len(fl)-1:b=side.length
            seg=substring(side,a,b)
            hid=seg.intersection(allbr); vis=seg.difference(allbr)
            for gg,l in ((vis,'walls'),(hid,'walls-hidden')):
                if gg.is_empty: continue
                for s in (gg.geoms if hasattr(gg,'geoms') else [gg]):
                    if s.length>1: add(AR[k],l,'rm-s-wall' if v else 'rm-s-water_edge',fmt(s.coords))
chan=unary_union(list(chint.values()))
# shrine rock
rock=[(1322,1144),(1322,1088),(1331,1075),(1344,1067),(1354,1064),(1364,1069),(1372,1077),(1379,1081),(1384,1091),(1387,1101),(1390,1107)]
rockE=[(1394,1107),(1397,1093),(1403,1085),(1409,1081),(1424,1082)]
massif=Polygon(rock+[(1390,1125),(1322,1170)]).buffer(0)
massE=Polygon(rockE+[(1445,1086),(1445,1130),(1394,1130)]).buffer(0)
# floor: the tiles' steps rounded, a slight wobble
f=full.buffer(16).buffer(-28).buffer(17)
if f.geom_type!='Polygon': f=max(f.geoms,key=lambda g:g.area)
ext=LineString(f.exterior.coords); n=int(ext.length//22); pts=[]
for i in range(n):
    p=ext.interpolate(i*ext.length/n); pts.append((p.x+random.uniform(-2.5,2.5),p.y+random.uniform(-2.5,2.5)))
f=Polygon(chaikin(pts,1,True)).buffer(0)
cleft=Polygon([(1379,1081),(1384,1091),(1387,1101),(1390,1107),(1394,1107),(1397,1093),(1403,1085),(1403,1070),(1379,1070)])
f=unary_union([f,cleft]).difference(unary_union([massif,massE])).buffer(0)
f=f.difference(chan)
f=f if f.geom_type=='Polygon' else MultiPolygon([g for g in f.geoms if g.area>150])
print('floor',f.area,[round(g.area) for g in getattr(f,'geoms',[f])],'walkable not drawn',full.difference(f).difference(chan).area,'drawn beyond',f.difference(full).area)
add('bamboo-forest','floor-L0','rm-f-floor_field',pathd(f),'floor-100','path')
for k,b in br.items():
    x0,y0,x1,y1=map(int,b.bounds); hz=x1-x0>y1-y0
    a={'b1':'middle-river','b2':'middle-river','c':'east-river','d':'south-river'}[k]
    add(a,'floor-L1','rm-f-floor_built',pathd(b),None,'path')
    for e in ([((x0,y0),(x1,y0)),((x0,y1),(x1,y1))] if hz else [((x0,y0),(x0,y1)),((x1,y0),(x1,y1))]): add(a,'walls','rm-s-wall_built',e)
# stone walls beside the path, hills
L=[('wall-t986ab',[(683,1246),(683,1284)]),('wall-t22664',[(723,1382),(723,1406),(727,1414),(735,1416),(745,1417)]),('wall-tf42b8',[(781,1478),(781,1512)]),
('wall-td7d4c',[(915,840),(915,896),(919,902),(931,904),(938,909)]),('wall-ta3891',[(941,940),(941,976)]),('wall-t051b2',[(886,1036),(895,1033),(908,1032)]),
('wall-t972f4',[(914,1039),(932,1039),(942,1034)]),('wall-t62b08',[(787,1064),(819,1064)]),('wall-t1e2a1',[(756,1071),(780,1071)]),('wall-t2c2c2',[(724,1136),(724,1180),(720,1189)]),
('wall-tc5340',[(940,753),(940,776)]),('wall-t8ab9a',[(948,777),(948,799),(944,808)]),('wall-t3cdd0',[(1016,682),(1024,680),(1046,680)]),('wall-te820c',[(1166,688),(1196,687)]),
('wall-t63ed2',[(1331,720),(1331,740)]),('wall-t82b98',[(1331,814),(1331,842)]),('wall-tcf340',[(1400,1021),(1400,1050)]),('wall-td3881',[(857,964),(861,951),(885,947),(910,950),(915,973)])]
for i,p in L: add('shrine' if 'cf340' in i else 'bamboo-forest','walls','rm-s-wall',p,i.replace('wall-','ledge-'))
add('shrine','walls','rm-s-wall',rock,'wall-tf1bd8'); add('shrine','walls','rm-s-wall',rockE,'wall-t5f31f')
add('shrine','walls','rm-s-wall_built',[(1380,1055),(1389,1055)]); add('shrine','walls','rm-s-wall_built',[(1395,1055),(1404,1055)])
for i,p in [('wall-tdd454',[(927,859),(938,859),(938,873),(946,873)]),('wall-t1c724',[(946,856),(946,873),(976,873),(976,858)]),(None,[(962,857),(962,873)]),
('wall-t784ed',[(954,873),(954,880),(964,880),(964,888),(973,888)]),(None,[(976,873),(983,873),(983,877)]),
('wall-tdbec3',[(992,877),(977,877),(977,904)]),('wall-tccdd9',[(992,884),(983,884),(983,898),(992,898)])]: add('ruin','walls','rm-s-wall_built',p,i)
NAMES={'bamboo-forest':'Bamboo Forest','northwest-river':'Northwest River','middle-river':'Middle River','east-river':'East River','south-river':'South River','ruin':'Ruin','shrine':'Shrine'}
c={};x=[]
def nid(k): c[k]=c.get(k,0)+1; return f'{k}-{c[k]}'
for a,nm in NAMES.items():
    x.append(f'<g id="{a}" data-name="{nm}">')
    for l,cl,p,i,t in out.get(a,[]):
        i=i or nid('floor' if t=='path' else 'wall')
        x.append(f'<path id="{i}" class="{cl}" data-layer="{l}" '+('fill-rule="evenodd" ' if 0 else '')+f'd="{p}"/>' if t=='path' else f'<polyline id="{i}" class="{cl}" data-layer="{l}" points="'+' '.join(f'{u},{v}' for u,v in p)+'"/>')
    x.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(x)+'\n</svg>'))
