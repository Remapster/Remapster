import sys; sys.path[:0]=['.','scratch']
import pickle, re, math, shapely
from shapely.geometry import LineString, Polygon, Point, box, MultiLineString
from shapely.ops import unary_union, linemerge, substring
def parts(g): return [p for p in getattr(g,'geoms',[g]) if not p.is_empty]
def ls(g): return [p for p in parts(g) if p.geom_type=='LineString']
G=pickle.load(open('scratch/geo.pkl','rb')); floor,land,ponds,tun,B,nof=[G[k] for k in('floor','land','ponds','tun','B','nof')]
AREAS=[('giwahb-watchtower','Giwahb Watchtower',790,620),('northern-way','Northern way',960,790),('bhaflau-way','Way to Bhaflau Thickets',1360,760),('al-zahbi-road','Road to Al Zahbi',1510,850),('eastern-watchtower','Eastern watchtower',1616,960),('northeast-woods','Northeast woods',1220,900),('judenah','Judenah Signal Tower',1420,1140),('zfech-rise','Zfech Rise',880,1040),('ghuluf-watchtower','Ghuluf Watchtower',450,1000),('western-woods','Western woods',650,1010),('halvung-hollow','Western hollow',560,1190),('central-woods','Central woods',1100,1140),('eastern-woods','Eastern woods',1250,1160),('southern-woods','Southern woods',1000,1450),('mamook-woods','Southwest woods',540,1500),('southwest-ridge','South ridge',640,1720),('southeast-hollow','Southeast hollow',1000,1620),('hazklah-islet','Hazklah Islet',1240,1680)]
out={a[0]:[] for a in AREAS}; out={'ground':[], 'coast':[], 'tunnels':[], **out}
names={'ground':'Ground','coast':'Coast','tunnels':'Tunnels',**{a[0]:a[1] for a in AREAS}}
n={'floor':0,'wall':0}
fmt=lambda c:' L'.join(f'{round(x)},{round(y)}' for x,y in c)
def dpoly(p): return ' '.join('M'+fmt(list(r.coords)[:-1])+' Z' for r in [p.exterior,*p.interiors])
def area(p): 
    c=p.centroid; return min(AREAS,key=lambda a:math.hypot(a[2]-c.x,a[3]-c.y))[0]
def fl(a,p,layer,cls,ex=''):
    n['floor']+=1; out[a].append(f'<path id="floor-{n["floor"]}" class="{cls}" data-layer="{layer}" fill-rule="evenodd"{ex} d="{dpoly(p)}"/>')
def wl(a,c,cls='rm-s-wall',closed=False,layer='walls',ex=''):
    c=[(round(x),round(y)) for x,y in c]; c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
    if len(c)<2: return
    n['wall']+=1; out[a].append(f'<path id="wall-{n["wall"]}" class="{cls}" data-layer="{layer}"{ex} d="M{fmt(c[:-1] if closed else c)}{" Z" if closed else ""}"/>')
pu=unary_union(ponds)
# ways past the exits
bh=LineString([(1359.5,767),(1359.5,719.5),(1328,719.5),(1328,702)]); bhP=bh.buffer(4.5,cap_style=2,join_style=2)
az=max(parts(floor.intersection(box(1548,780,1650,866))),key=lambda g:g.area)
az=az.intersection(box(1548,811,1628,850))
fl0=floor.difference(unary_union([bhP,box(1548,780,1650,868)])).difference(pu)
for p in parts(fl0):
    if p.area>400: fl('ground',p,'floor-L0','rm-f-floor_field')
fl('bhaflau-way',bhP,'context','rm-f-floor_field',' data-covered="no"')
for p in parts(az): fl('al-zahbi-road',p,'context','rm-f-floor_field',' data-covered="no"')
# coast and terrain edges
coast=[]
for p in parts(land):
    for r in [p.exterior,*p.interiors]: coast+=ls(LineString(r.coords).simplify(2).difference(nof))
coast=[c for c in ls(linemerge(MultiLineString(coast))) if c.length>40]
hk=unary_union([box(0,0,300,300),box(0,1935,2048,2048)]); coast=[g for c in coast for g in ls(c.difference(hk)) if g.length>40]
for c in coast: wl('coast',list(c.coords),closed=c.is_ring)
CU=unary_union(coast); E=[]
W=G['edgeN']; azbox=box(1546,780,1650,868)
for p in parts(floor):
    for r in [p.exterior,*p.interiors]:
        L=LineString(r.coords); s=0; runs=[]; N=int(L.length)
        on=[W.contains(q) and CU.distance(q)>4 and not azbox.contains(q) for q in (L.interpolate(i) for i in range(N+1))]
        i=0
        while i<=N:
            if on[i]:
                j=i
                while j<N and on[j+1]: j+=1
                if runs and i-runs[-1][1]<=16: runs[-1][1]=j
                else: runs.append([i,j])
                i=j
            i+=1
        E+=[substring(L,a,b).simplify(1.5) for a,b in runs if b-a>=24]
TM=unary_union([substring(q['c'],0,q['c'].length).buffer(6) for q in tun])
E=[g for e in E for g in ls(e.difference(unary_union([TM,pu.buffer(3)]))) if g.length>=18]
EU=unary_union([CU,*E])
# banks
near=EU.buffer(6); cut=unary_union([near,box(1316,698,1372,788),azbox])
K=[g for b in B for g in ls(b.difference(cut))]
def ends(g): return [Point(g.coords[0]),Point(g.coords[-1])]
KK=[]
tree=lambda i:unary_union([k for j,k in enumerate(K) if j!=i])
for i,g in enumerate(K):
    o=unary_union([k for j,k in enumerate(K) if j!=i and k.distance(g)<9]+[EU.intersection(g.buffer(12))])
    j=sum((not o.is_empty) and o.distance(p)<7 for p in ends(g))
    if g.length>=(34 if j==0 else 15 if j==1 else 5): KK.append(g)
KK=ls(linemerge(MultiLineString(KK)))+[LineString([(1354,790),(1355,767),(1355,724),(1324,724),(1323,703)]),LineString([(1368,790),(1364,767),(1364,715),(1333,715),(1332,703)])]
# ends that nearly meet share a point
pts=[p for g in KK for p in ends(g)]; res=[]
for i,g in enumerate(KK):
    c=[tuple(map(round,q)) for q in g.simplify(2).coords]; o=unary_union([k for j,k in enumerate(KK) if j!=i]+[EU])
    for e in (0,-1):
        p=Point(c[e]); d=o.distance(p)
        if 0<d<=8:
            q=shapely.ops.nearest_points(o,p)[0]; c.insert(0 if e==0 else len(c),(round(q.x),round(q.y)))
    res.append(c)
from opener import openup
res=openup([LineString(c) for c in res if len(c)>1]+E,coast,floor,pu,tun)
res=[h for g in res for h in ls(g.difference(box(786,1614,812,1640))) if h.length>4]
res+=[LineString(c) for c in ([(696,1474),(698,1490),(696,1508),(697,1520),(690,1529)],[(531,1158),(536,1164),(537,1184),(540,1190),(543,1191)],[(812,1136),(808,1143),(808,1164),(812,1171),(809,1177)],[(918,889),(916,880),(919,874),(919,857),(922,854),(934,854),(938,858),(938,878),(936,895)])]
for g in res: wl(area(g),list(g.coords),closed=g.is_ring)
# tunnels
for q in tun:
    c=q['c'].simplify(2.2); f=c.length/q['c'].length; d=q['d']*f; s0=max(0,q['s0']-2)
    if d>0:
        a=substring(c,s0,d); fl('tunnels',a.buffer(4.5,cap_style=2,join_style=2),'floor-L0','rm-f-paper')
        for sd in (4.5,-4.5): wl('tunnels',list(a.offset_curve(sd,join_style=2).coords),'rm-s-trail')
        b=substring(c,d,min(c.length,d+50)); fl('tunnels',b.buffer(4.5,cap_style=2,join_style=2),'context','rm-f-paper',' data-covered="yes"')
# towers
def octa(x,y,r=11,k=6): return [(x-k,y-r),(x+k,y-r),(x+r,y-k),(x+r,y+k),(x+k,y+r),(x-k,y+r),(x-r,y+k),(x-r,y-k)]
for a,(x,y) in (('giwahb-watchtower',(784,591)),('ghuluf-watchtower',(432,1010))): wl(a,octa(x,y)+octa(x,y)[:1],'rm-s-wall_built',True)
o=octa(1616,944); n['floor']+=1; out['eastern-watchtower'].append(f'<path id="floor-{n["floor"]}" class="rm-s-room" data-layer="interiors" d="M{fmt([(1605,942)]+[o[7]]+o[:7]+[(1605,946)])}"/>')
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
body='\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in out.items() if v)
open('out/drawing.svg','w').write(head+'\n'+body+'\n</svg>\n'); print(n)
