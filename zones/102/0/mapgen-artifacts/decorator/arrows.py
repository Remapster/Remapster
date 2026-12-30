import re,math,json,sys
sys.path.insert(0,'scratch')
from near import W,near
from shapely.geometry import LineString,Polygon,box,Point
from shapely.ops import unary_union
from shapely.affinity import rotate,translate
s=open('out/decor.svg').read()
lines=unary_union([LineString(P).buffer(1.5) for i,P in W if len(P)>1])
obs=[]
for m in re.finditer(r'<use id="((?:tree|hill)-\d+)"[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',s):
    x,y,w,h=map(float,m.groups()[1:]); obs.append(Polygon([(x+w/2,y),(x+w,y+.8*h),(x+w/2,y+h),(x,y+.8*h)]))
d=re.search(r'<path id="roads"[^>]* d="([^"]+)"',s)[1]
obs.append(Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',d)]).buffer(3))
L={l['id']:l for l in json.load(open('out/labels.json'))['labels']}
for b in [(646,1354,812,1465),(888,1150,1099,1205),(771,921,774,925)]: obs.append(box(*b))
obs.append(LineString([(772,921),(795,1337)]).buffer(1)); obs.append(LineString([(1360,1048),(1502,1190)]).buffer(1));obs.append(LineString([(1056,896),(1056,579)]).buffer(1))
obs=[o for o in obs if o.centroid.distance(Point(1504,1294))>4]+[Polygon([(1508,1262),(1524,1307),(1508,1318),(1492,1307)])]
obs=unary_union(obs)
dr=unary_union([LineString(f['geometry']['coordinates']) for f in json.load(open('stops.geojson'))['features'] if f['properties'].get('kind')=='drop' and len(f['geometry']['coordinates'])>1])
A={'W':180,'NE':-45,'SE':45,'N':-90,'E':0,'SW':135,'S':90,'NW':-135}
spots=[('d5',487,616,'W'),('c6',440,725,'NE'),('f6',720,722,'SE'),('f7',740,900,'N'),('h8',997,965,'N'),('d8',540,1028,'E'),('e8',689,1042,'SW'),('g10',964,1274,'S'),('j6',1244,745,'E'),('j7',1397,840,'NW'),('k7',1515,805,'N'),('l10',1498,1282,'E'),('k11',1434,1398,'E')]
out=[]
for n,x,y,D in spots:
    c=[]
    for dx in range(-60,61,2):
        for dy in range(-60,61,2):
            q=near(x+dx,y+dy)
            if q[0]>1 or not q[1].startswith('ledge'): continue
            p=q[2]
            if dr.distance(Point(p))>4: continue
            # tangent over the 16 px round the spot
            own=unary_union([LineString(P) for i,P in W if i==q[1]])
            if own.project(Point(p))<10 or own.length-own.project(Point(p))<10: continue
            t=own.project(Point(p)); a=own.interpolate(max(0,t-10)); b=own.interpolate(min(own.length,t+10))
            th=math.degrees(math.atan2(b.y-a.y,b.x-a.x))
            th=min((th+90,th-90),key=lambda v:abs((v-A[D]+180)%360-180))
            if abs((th-A[D]+180)%360-180)>50: continue
            for K in (.55,.5,.45,.4,.35,.3):
                g=[box(7,-9*K,68*K,9*K),box(-44*K,-4*K,-6,4*K)]
                g=[translate(rotate(k,th,origin=(0,0)),*p) for k in g]
                cl=min([k.distance(lines) for k in g]+[k.distance(obs) for k in g])
                if cl<1.5: continue
                c.append((K*30+2*min(cl,4)-math.hypot(dx,dy)*.25,K,round(p[0]),round(p[1]),round(th),round(cl,1),q[1])); break
    print(n,D,max(c) if c else None)
    if c: out.append((n,)+max(c)[1:5])
json.dump(out,open('scratch/arrows.json','w'))
# trees
for t,dx,dy in [('31',0,0),('46',0,0),('51',0,0)]:
    m=re.search(r'id="tree-%s"[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"'%t,s); X,Y,w,h=map(float,m.groups())
    if t=='31': X=2272-X-w
    r=[]
    for dx in range(-14,15,1):
        for dy in range(-14,15,1):
            x,y=X+dx,Y+dy; T=Polygon([(x+w/2,y),(x+w,y+.8*h),(x+w/2,y+h),(x,y+.8*h)])
            if T.distance(lines)>=4: r.append((round(math.hypot(dx,dy),1),dx,dy))
    print(t,sorted(r)[:4])
