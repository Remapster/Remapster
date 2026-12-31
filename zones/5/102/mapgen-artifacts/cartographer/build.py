import json,re,sys
from shapely.geometry import Polygon,LineString,MultiPolygon,Point,box,MultiLineString
from shapely.ops import unary_union,split,linemerge
from shapely.geometry.polygon import orient
d=json.load(open('walkable.geojson'))['features']
W=[Polygon(f['geometry']['coordinates'][0],[h for h in f['geometry']['coordinates'][1:] if Polygon(h).area>60]).buffer(0) for f in d]
P=lambda *c:Polygon(c).buffer(0)
def poly(s): return P(*[tuple(map(float,p.split(','))) for p in s.split()])
# ---- pieces: name, layer, walkable pieces, hand shapes for the cut, mouths (line, side point of the way beyond), context shapes
north=box(1020,600,1380,745)
spur=box(778,1060,791,1088)
A={
'north-cave':dict(z=0,w=[0],hand=['1355.5,697 1364,697 1364,714 1369,716 1372,717 1372,725 1364,725 1360,726 1352,724 1348,725 1348,717 1354,716 1356,713'],
  ctx=['1346,717 1338,716.5 1332.5,714 1331,706 1323.5,706 1324.5,716 1329,723 1337,725.5 1346,725 1350,724.5 1350,717',
       '1370,717 1379,717 1388,718 1396,722 1400,730 1399,752 1391,752 1390.5,735 1387,728 1380,725.5 1370,725',
       '1068.5,703 1068,716 1069,737 1076.5,737 1076,716 1075.5,703'],
  mouths=['1348,712 1348,730','1372,712 1372,730','1064,705 1080,705']),
'central-cave':dict(z=0,w=[3,6],hand=['1048,1100 1055,1100.5 1064,1100.5 1064,1107.5 1055,1107.5 1048,1107','1100,950 1108.5,950 1108,962 1100.5,962','1100.8,1020 1107.6,1020 1107.6,1028 1100.8,1028'],
  ctx=['1052,1100 1044,1099 1034,1098 1020,1098 1020,1111 1034,1111 1044,1108 1052,1107',
       '1036,993 1030,993 1004,994 1004,1002 1030,1001 1036,1001',
       '1088,908 1097,907 1100,904 1100,880 1108,880 1108,906 1105,911 1098,915 1088,915.5',
       '1165,962 1164.5,952 1165,928 1172,928 1172,952 1171.5,962'],
  mouths=['1050,1094 1050,1114','1034,988 1034,1006','1090,902 1090,920','1158,959 1178,959']),
'east-cave':dict(z=0,w=[2],hand=['1396,814 1402,812.5 1418,812 1424,810 1430,812 1440,812 1448,812.5 1453,814 1458,814 1460,816.5 1458,820.5 1453,822 1448,821.5 1443,820 1431,820 1428,824 1428,834 1420.5,834 1420,824 1417,820 1408,819.5 1398,819.5 1398,817',
   '1548.5,983 1556,983 1555.5,994 1548.5,994'],
  ctx=['1548.5,990 1555.5,990 1556,1024 1548,1024','1356.5,892 1363.5,892 1364,930 1356,930'],
  mouths=['1540,992 1564,992','1350,898 1370,898']),
'south-cave':dict(z=0,w=[1],hand=['1340,1357 1352,1356.5 1352,1363.5 1340,1363.5'],
  ctx=['1344,1357 1336,1356.5 1310,1356 1310,1365 1336,1364 1344,1363.5','1314,1100.5 1304,1100 1280,1100.5 1280,1107.5 1304,1107.5 1314,1107.5'],
  mouths=['1342,1350 1342,1370','1311,1096 1311,1112']),
'west-low':dict(z=0,w=[7,9],hand=['748.7,1060 749,1050 751,1043 755,1038.5 760,1037 766,1038 773,1037.5 778,1039 781,1041 781,1053 777,1052 773,1046.5 765,1045 760,1046 757,1050 756,1060','856,1101 872,1100.5 876,1098 877,1088 884,1088 884,1100 880,1106 873,1108 856,1107.5'],
  ctx=['702,1099 698,1097.5 668,1097.5 668,1106 698,1106 702,1106.5','814,1218 814,1222 817,1252 826,1252 823,1222 821,1218',
       '876.5,1096 877,1062 884,1062 884.5,1096'],
  mouths=['699,1090 699,1112','806,1222 830,1222','868,1091 892,1091']),
'west-middle':dict(z=1,w=[4,10,11,12,15,17],minus=spur,hand=['774,1069 781,1068.8 790,1069 798,1068.5 798,1075.5 790,1075.5 782,1076 774,1075','779.5,1087.5 789,1087.5 788,1096 780,1096',
     '715.7,1058 715.2,1051 717.5,1045 717.3,1038 720,1036 725,1036 727,1039 727,1046 724.3,1052 724.3,1058',
     '748.3,1118 749,1125 748,1130 749,1135 756,1135 757,1129 755.7,1118','848,1196 872,1196 876,1199 874,1203 848,1204'],
  ctx=['702,1070 698,1069.5 668,1069.5 668,1078 698,1078 702,1077.5','844,1218 842.5,1222 840,1252 849,1252 851,1222 851.5,1218'],
  mouths=['699,1062 699,1086','834,1222 858,1222','778,1088 791,1088']),
'west-spur':dict(z=2,w=[4],clip=spur,hand=['779.5,1090 780,1078 781,1070 783,1067 787,1067 789.5,1070 788.5,1078 789,1090'],ctx=[],mouths=['770,1088 800,1088'],beyond=[(784,1090)]),
'west-high':dict(z=3,w=[5,8,13,14,16,18,19,20],hand=[],
  ctx=['740,1068.5 736,1068.5 724,1068.5 724,1075.5 736,1075.5 740,1075.5','845,1180 844.5,1184 844.5,1197 852,1197 852,1184 852,1180'],
  mouths=['737,1060 737,1084','838,1183 860,1183']),
}
NAMES={'north-cave':'North cave','central-cave':'Central cave','east-cave':'East cave','south-cave':'South cave','west-low':'West cave, low tunnels','west-middle':'West cave, middle tunnels','west-spur':'West cave, end over the middle tunnel','west-high':'West cave, high tunnels'}
R=lambda p:(int(round(p[0])),int(round(p[1])))
def rnd(p):
    f=lambda r:[q for i,q in enumerate(map(R,r.coords[:-1]))]
    def dd(l):
        o=[]
        for q in l:
            if not o or o[-1]!=q:o.append(q)
        return o
    q=Polygon(dd(f(p.exterior)),[dd(f(h)) for h in p.interiors if Polygon(h).area>60])
    q=q.buffer(0)
    return max(q.geoms,key=lambda a:a.area) if q.geom_type!='Polygon' else q
def clean(g):
    g=g.buffer(.75,join_style=1).buffer(1.6).buffer(-3.2).buffer(1.6)
    g=g.simplify(.7)
    return g
def dp(cs,close=False): return 'M'+' L'.join(f'{x:g},{y:g}' for x,y in cs)+(' Z' if close else '')
def pd(p): return ' '.join(dp(R_.coords[:-1],True) for R_ in [p.exterior,*p.interiors])
floors={};out={k:[] for k in A};walls={}
for k,a in A.items():
    ws=[W[i] for i in a['w']]
    if 'clip' in a: ws=[]
    if 'minus' in a: ws=[w.difference(a['minus']) for w in ws]
    M=[LineString([tuple(map(float,q.split(','))) for q in m.split()]) for m in a['mouths']]
    H=[poly(h).buffer(-.6) for h in a['hand']]; C=[poly(c).buffer(-.6) for c in a['ctx']]
    U=clean(unary_union(ws+H+C))
    # put the mouths' end points on the outline as whole px first
    parts=[U] if U.geom_type=='Polygon' else list(U.geoms)
    fl=[];cx=[]
    cu=unary_union(C) if C else Polygon()
    bey=[Point(b) for b in a.get('beyond',[])]
    for p in parts:
        if p.area<40: continue
        todo=[p]
        for m in M:
            n=[]
            for q in todo: n+= [g for g in split(q,m).geoms] if q.intersects(m) else [q]
            todo=n
        for q in todo:
            if q.area<12: continue
            q2=rnd(q)
            if k=='west-middle' and False: pass
            (cx if (C and q.intersection(cu.buffer(.8)).area>.75*q.area) else fl).append(q2)
    if k=='west-spur': fl=[f for f in fl if f.centroid.y<1088]
    if k=='west-middle': fl=[f for f in fl]
    floors[k]=(fl,cx)
    print(k,'floor',[ (tuple(map(int,f.bounds)),len(f.exterior.coords),len(f.interiors)) for f in fl],'ctx',[tuple(map(int,f.bounds)) for f in cx])
# the spur and the middle tunnels share the seam's two points
sp=floors['west-spur'][0][0]; mi=floors['west-middle'][0][0]
sm=[p for p in mi.exterior.coords if p[1]==1088 and 770<p[0]<800]; print('seam',sm)
lo,hi=min(sm),max(sm)
floors['west-spur']=([Polygon([(lo if p[0]<784 else hi) if p[1]==1088 else p for p in sp.exterior.coords])],[])
# the high way's last bit lies over the middle tunnel: the middle floor has a gap there
hc=[c for c in floors['west-high'][1] if c.centroid.y>1150][0]
GAP=box(835,1183,860,1194)
fl,cx=floors['west-middle']
MID_FULL=fl
# slivers of a lower tunnel along an upper one
for k in A:
    up_=unary_union([Polygon()]+[unary_union(floors[j][0]) for j in A if A[j]['z']>A[k]['z']])
    if up_.is_empty: continue
    n=[]
    for f in floors[k][0]:
        df=f.difference(up_); op=df.buffer(-2.4).buffer(2.7)
        sl=df.difference(op); g=[x for x in getattr(sl,'geoms',[sl]) if x.area>12 and x.distance(up_)<.1 and not (int(x.bounds[0])==850)]
        if k=='west-low' and f.bounds[0]<720: g.append(box(757,1042,781.5,1056).difference(up_))
        if g: print(k,'slivers',[tuple(map(int,x.bounds)) for x in g]); f=rnd(f.difference(unary_union(g).buffer(.05)).buffer(-.3).buffer(.3))
        n.append(f)
    floors[k]=(n,floors[k][1])
# walls: the floor's outline without the mouths
def mouthline(cs,ms): 
    (a,b)=cs
    s=LineString(cs)
    return any(m.distance(Point(a))<.8 and m.distance(Point(b))<.8 for m in ms)
vis={};hid={}
tot={k:unary_union(v[0]) for k,v in floors.items()}
for k,a in A.items():
    M=[LineString([tuple(map(float,q.split(','))) for q in m.split()]) for m in a['mouths']]
    L=[]
    for f in floors[k][0]:
        for r in [f.exterior,*f.interiors]:
            c=list(r.coords);n=len(c)-1
            keep=[not mouthline((c[i],c[i+1]),M) for i in range(n)]
            if all(keep): L.append(c);continue
            s=keep.index(False);cur=[]
            for j in range(1,n+1):
                i=(s+j)%n
                if keep[i]:
                    if not cur: cur=[c[i]]
                    cur.append(c[i+1])
                elif cur: L.append(cur);cur=[]
            if cur:L.append(cur)
    up=unary_union([Polygon()]+[tot[j] for j in A if A[j]['z']>a['z']])
    upw=up.boundary
    vis[k]=[];hid[k]=[]
    for l in L:
        s=LineString(l)
        if up.is_empty or not s.intersects(up): vis[k].append(l);continue
        near=upw.buffer(2.6)
        v=s.difference(up).difference(near) ; h=s.intersection(up).difference(near)
        # a crossing line runs on to the upper wall; only stretches along it are dropped
        def runs(g): 
            g=[g] if g.geom_type=='LineString' else list(getattr(g,'geoms',[]))
            g=[x for x in g if x.geom_type=='LineString']
            m=linemerge(g) if len(g)>1 else (g[0] if g else None)
            return [] if m is None else ([m] if m.geom_type=='LineString' else list(m.geoms))
        def full(g,region):
            o=[]
            for r in runs(s.intersection(region) if region is up else s.difference(up)):
                deep=r.difference(near)
                if deep.length<3: continue
                for q in runs(deep):
                    if q.length<3: continue
                    # stretch back to the upper wall where the line meets it
                    a0,b0=r.project(Point(q.coords[0])),r.project(Point(q.coords[-1]))
                    a0,b0=min(a0,b0),max(a0,b0)
                    from shapely.ops import substring
                    for sg in (-1,1):
                        t=a0 if sg<0 else b0; best=t; bd=upw.distance(r.interpolate(t)); st=t
                        while 0<=t<=r.length and abs(t-st)<=6:
                            dd_=upw.distance(r.interpolate(t))
                            if dd_<bd-.05: bd=dd_;best=t
                            if dd_<.4: break
                            t+=sg*.25
                        if sg<0:a0=best
                        else:b0=best
                    o.append(substring(r,a0,b0))
            return o
        for q in full(v,None): vis[k].append(q.coords)
        for q in full(h,up): hid[k].append(q.coords)
NOH=box(776,1060,796,1074.6)
for k in hid: hid[k]=[h for h in hid[k] if not NOH.contains(LineString(h).interpolate(.5,normalized=True))]
floors['west-middle']=([rnd(g) for f in floors['west-middle'][0] for g in f.difference(GAP).geoms],floors['west-middle'][1])
LN={}
LEDGE={'west-high':['779,1046 784,1045 789,1045'],'north-cave':['1356,698 1360,698 1364,700'],'central-cave':['1062,1100 1061,1104 1060,1108','1100,954 1104,955 1108,957'],
 'east-cave':['1548,986 1552,987 1556,988'],'south-cave':['1350,1356 1349,1360 1348,1364']}
from shapely.ops import nearest_points
s=open('drawing.svg').read();body=[];n=0;fn=0
for k in A:
    g=[f'<g id="{k}" data-name="{NAMES[k]}">']
    fl,cx=floors[k]
    for f in cx: fn+=1;g.append(f'<path id="floor-{fn}" class="rm-f-floor_field" data-layer="context" data-covered="no" fill-rule="evenodd" d="{pd(f)}"/>')
    lo_=unary_union([Polygon()]+[tot[j] for j in A if A[j]['z']<A[k]['z']])
    fl2=[]
    for f in fl:
        ov=f.intersection(lo_).buffer(-.8).buffer(.8)
        bs=[box(*(round(v)+(-1 if i<2 else 1) for i,v in enumerate(o.bounds))) for o in getattr(ov,'geoms',[ov]) if o.area>15]
        reg=unary_union(bs) if bs else Polygon()
        if k=='west-middle': reg=reg.difference(box(700,1060,745,1097))
        for lv,part in ((0,f.difference(reg)),(1,f.intersection(reg))):
            fl2+=[(lv,rnd(x)) for x in getattr(part,'geoms',[part]) if x.geom_type=='Polygon' and x.area>3]
    print(k,[(lv,tuple(map(int,x.bounds))) for lv,x in fl2])
    for lv,f in fl2: fn+=1;g.append(f'<path id="floor-{fn}" class="rm-f-floor_field" data-layer="floor-L{lv}" fill-rule="evenodd" d="{pd(f)}"/>')
    for lay,ls in (('walls',vis[k]),('walls-hidden',hid[k])):
        for l in ls:
            q=[]
            for p in map(R,l):
                if not q or q[-1]!=p:q.append(p)
            if len(q)<2: continue
            cl=q[0]==q[-1] and len(q)>3
            n+=1;g.append(f'<path id="wall-{n}" class="rm-s-wall" data-layer="{lay}" d="{dp(q[:-1] if cl else q,cl)}"/>')
    for i,l in enumerate(LEDGE.get(k,[])):
        c=[tuple(map(float,q.split(','))) for q in l.split()]
        b=unary_union([LineString(v) for v in vis[k]])
        # ends at the nearest vertex-free point of the wall
        for e in (0,-1):
            p=nearest_points(b,Point(c[e]))[0]; c[e]=(p.x,p.y)
        g.append(f'<path id="ledge-{LN.setdefault((k,i),len(LN)+1)}" class="rm-s-wall" data-layer="walls" d="{dp(list(map(R,c)))}"/>')
    g.append('</g>');body.append('\n'.join(g))
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(body)+'\n</svg>'))
