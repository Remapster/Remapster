import json,re
from shapely.geometry import shape,Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
g=shape(d['features'][0]['geometry'])
def ring(r,t=1.4):
    # keep the corners at the data's edge exact
    p=[(round(x),round(y)) for x,y in r.simplify(t).coords]
    q=[p[0]]
    for a in p[1:]:
        if a!=q[-1]: q.append(a)
    return q
ext=ring(g.exterior)
# square passage mouths
MOUTH=[((832,986),(832,998)),((859,832),(870,832)),((1115,768),(1126,768)),((1243,960),(1253,960)),((986,1217),(998,1217)),((1281,1242),(1281,1254))]
def near(p,q): return abs(p[0]-q[0])<=2 and abs(p[1]-q[1])<=2
e=[]
for p in ext[:-1]:
    for m in MOUTH:
        for q in m:
            if near(p,q): p=q
    if not e or p!=e[-1]: e.append(p)
if e[0]==e[-1]: e.pop()
for m in MOUTH:
    for q in m: assert q in e,(q,)
holes=[ring(r) for r in g.interiors]
full=Polygon(e,holes); print('valid',full.is_valid,len(e),[len(h) for h in holes])
AREAS={'north-tunnel':box(975,700,1200,835),'north-west-cave':box(700,700,883,900),
 'south-west-caves':box(850,1072,1015,1300)}
CAVES=unary_union([box(1131,880,1400,1300),box(1020,1072,1400,1300),box(1096,1030,1400,1300)])
out={}
def add(a,s): out.setdefault(a,[]).append(s)
n=[0,0]
def path(pts,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
def floor(a,polyg,layer='floor-L0',cls='rm-f-floor_field',extra=''):
    for p in (polyg.geoms if hasattr(polyg,'geoms') else [polyg]):
        if p.geom_type!='Polygon' or p.area<2: continue
        n[0]+=1
        rs=[[(round(x),round(y)) for x,y in r.coords[:-1]] for r in [p.exterior,*p.interiors]]
        add(a,f'<path id="floor-{n[0]}" data-layer="{layer}" class="{cls}" fill-rule="evenodd" d="{" ".join(path(r,True) for r in rs)}"{extra}/>')
def line(a,pts,cls='rm-s-wall',kind='wall',close=False,layer='walls',id=None):
    n[1]+=1
    add(a,f'<path id="{id or f"{kind}-{n[1]}"}" data-layer="{layer}" class="{cls}" d="{path(pts,close)}"/>')
CTX=[('west-tunnel',[(832,986),(798,986),(798,998),(832,998)]),('north-west-cave',[(859,832),(859,798),(870,798),(870,832)]),
('north-tunnel',[(1115,768),(1115,734),(1126,734),(1126,768)]),('east-caves',[(1243,960),(1243,926),(1253,926),(1253,960)]),
('south-west-caves',[(986,1217),(998,1217),(998,1251),(986,1251)]),('east-caves',[(1281,1242),(1315,1242),(1315,1254),(1281,1254)])]
for a,p in CTX: floor(a if a!='west-tunnel' else 'camp',Polygon(p),'context')
rest=full
for a,b in AREAS.items(): floor(a,rest.intersection(b)); rest=rest.difference(b)
floor('east-caves',rest.intersection(CAVES)); rest=rest.difference(CAVES)
floor('camp',rest)
# walls: the outline, cut at the mouths, and by area
def areaof(p):
    q=Point(p)
    for a,b in AREAS.items():
        if b.covers(q): return a
    return 'east-caves' if CAVES.covers(q) else 'camp'
cuts=[frozenset(m) for m in MOUTH]
i0=next(i for i in range(len(e)) if frozenset((e[i],e[(i+1)%len(e)])) in cuts)
r=e[i0+1:]+e[:i0+1]
runs=[[r[0]]]
for a,b in zip(r,r[1:]):
    if frozenset((a,b)) in cuts: runs.append([b])
    else: runs[-1].append(b)
for run in runs:
    cur=[run[0]]; ar=areaof(run[0])
    for i,p in enumerate(run[1:],1):
        cur.append(p); na=areaof(p)
        if na!=ar and i<len(run)-1:
            line(ar,cur); cur=[p]; ar=na
    if len(cur)>1: line(ar,cur)
for h in holes: line('east-caves' if Polygon(h).area>3000 else 'camp',h[:-1],close=True)
# ledges
P=lambda s:[tuple(map(int,q.split(','))) for q in s.split()]
outline=[LineString(x) for x in [e+[e[0]]]+holes]
def snap(p):
    o=min(outline,key=lambda o:o.distance(Point(p))); q=o.interpolate(o.project(Point(p)))
    v=min((c for c in o.coords),key=lambda c:Point(c).distance(q))
    if Point(v).distance(q)<3: q=Point(v)
    return (round(q.x),round(q.y))
def ledge(s,a=True,b=True,id=None):
    p=P(s)
    if a: p[0]=snap(p[0])
    if b: p[-1]=snap(p[-1])
    line('camp',p,kind='ledge',id=id)
ledge('985,858 976,863 966,864 948,863 947,877 944,881 931,884 928,888 927,911 933,917 935,922 933,929 925,934 909,928 886,928 883,933 881,946 863,949 863,968 868,973 882,975 884,993 911,993 920,986 930,987 934,994 928,1011 926,1036 944,1037 947,1042 948,1052 951,1056 962,1056 979,1060 985,1065')
ledge('999,1062 1008,1057 1033,1056 1037,1052 1039,1038 1057,1037 1057,1009 1050,1002 1050,993 1055,987 1060,986 1075,992 1100,993 1101,976 1106,973 1116,972 1121,968 1120,958 1124,941 1128,936')
ledge('999,856 1005,860 1022,864 1034,864 1047,873 1054,872 1061,867',True,False)
ledge('1064,877 1075,874 1084,865 1100,863 1101,877 1103,881 1116,883 1120,888 1121,912 1126,919',False)
B=['941,851 941,867 929,876 918,878','878,918 876,929 867,940 851,941','855,978 865,980 876,989 877,1005','915,1043 931,1044 940,1055 941,1066',
'1070,1044 1052,1044 1044,1056 1042,1067','1130,978 1120,980 1108,988 1108,1005','1107,851 1108,868 1113,873 1129,878']
for b in B: ledge(b)
C=['947,851 948,863','919,886 928,888','885,919 886,928','854,947 863,949','856,971 863,968','884,1003 884,993','917,1036 926,1036','950,1065 951,1056',
'1067,1036 1057,1037','1034,1064 1033,1056','1128,969 1121,968','1101,1004 1100,993','1101,852 1100,863','1129,887 1120,888']
for c in C: ledge(c,True,False)
h2=P('967,982 970,970 974,967 988,970 994,968 1010,967 1013,970 1012,998 1007,1005 995,1012 986,1012 975,1003 971,994')
h1=P('1034,919 1032,931 1032,948 1036,949 1056,949 1062,948 1068,943 1076,931 1076,925 1067,911 1062,908 1052,907 1046,903 1034,906 1031,911')
line('camp',h2,kind='ledge',close=True); line('camp',h1,kind='ledge',close=True)
line('camp',P('971,994 973,979 979,975 989,975 994,968'),kind='ledge')
line('camp',P('1052,907 1044,909 1039,915 1039,925 1032,937'),kind='ledge')
# bridges
def bridge(poly,edges):
    floor('camp',Polygon(P(poly)),'floor-L1','rm-f-floor_built')
    for q in edges: line('camp',P(q),cls='rm-s-wall_built')
e1='975,977 975,943 973,941 973,936 975,934 975,899 973,897 973,890 976,888 981,888 984,891 1020,891 1025,886 1034,886 1038,891 1038,897 1048,909'
e2='1043,913 1033,902 1026,902 1020,898 982,898 982,934 984,936 984,941 982,943 982,977'
bridge(e1+' '+e2,[e1.replace('975,977','975,976').replace('1048,909','1046,907'),e2.replace('982,977','982,975')])
bridge('1054,946 1061,946 1061,988 1054,988',['1054,946 1054,988','1061,946 1061,988'])
bridge('932,990 974,990 974,997 932,997',['932,990 974,990','932,997 974,997'])
H=[(937,855),(876,920),(873,996),(940,1058),(1031,1058),(1098,996),(1098,855)]
V=[(920,876),(855,937),(856,967),(918,1034),(1060,1034),(1122,966),(1122,876)]
# small bridges: deck from the cliff to its inner side, only that side has a line
def small(rect,edge):
    n[0]+=1
    q=box(*rect).intersection(full)
    if q.geom_type!='Polygon': q=max(q.geoms,key=lambda t:t.area)
    c=[(round(x),round(y)) for x,y in q.exterior.coords[:-1]]
    add('camp',f'<path id="floor-{n[0]}" data-layer="floor-L1" class="rm-f-floor_built" d="{path(c,True)}"/>')
    line('camp',edge,cls='rm-s-wall_built')
for x,y in H:
    x,w=(x-1,15) if (x,y)==(876,920) else (x+1,12)
    if y in(855,920): small((x,y-9,x+w,y+6),[(x,y+6),(x+w,y+6)])   # cliff to the north
    else: small((x,y,x+w,y+14),[(x,y),(x+w,y)])
for x,y in V:
    y,w=(y-1,15) if y in(876,966) else (y+1,12)
    if x in(1060,1122): small((x,y,x+14,y+w),[(x,y),(x,y+w)])      # cliff to the east
    else: small((x-9,y,x+6,y+w),[(x+6,y),(x+6,y+w)])
s=open('drawing.svg').read()
names={'camp':'Camp','north-tunnel':'North Tunnel','north-west-cave':'North-west Cave','south-west-caves':'South-west Caves','east-caves':'East Caves'}
body=''.join(f'<g id="{a}" data-name="{t}">\n'+'\n'.join(out[a])+'\n</g>\n' for a,t in names.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
