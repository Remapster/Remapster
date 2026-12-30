# r0 2026-12-29, remark gas-blocked: the way runs on through 16 gaps, the hills apart. scratch/tor_new.svg -> out/drawing.svg
import re,shapely
from shapely.geometry import *
from shapely.ops import unary_union
s=open('scratch/tor_new.svg').read()
WAY={'1386,998':([(1380,995.5),(1385.5,997.8),(1391,999.7)],5.5),'1400,1000':([(1394,1000),(1399,999.2),(1405,994.5)],5.5),
'1220,1042':([(1215,1042.5),(1228,1042.7)],5.5),'695,888':([(691.5,882.5),(695,887.7),(701,891)],5.5),
'696,983':([(694.8,973),(695.2,980),(697,985),(698,993)],5.5),'696,983b':([(688,979.8),(696,982)],4.5),
'699,1050':([(692,1040),(694.5,1046),(698,1050),(703,1054.5)],6),'808,1129':([(801,1122),(806.5,1128.5),(809,1135)],5.5),
'808,1159':([(801.5,1156.3),(808.5,1159.2),(811.7,1163),(813.5,1167.7)],5.5),'776,1194':([(769,1188),(774.5,1193),(777.7,1199)],5.5),
'1315,974':([(1313.5,964),(1314.8,971),(1315,979)],5.5),'1429,1160':([(1418,1162),(1427,1161.4),(1432.3,1157.8),(1436,1149.5)],5.5),
'1429,1160b':([(1430,1169),(1430,1161)],5),'1234,1219':([(1226,1215),(1231.5,1216.6),(1235,1218.5),(1241,1218)],5.5),
'1323,1224':([(1315,1220.3),(1321,1222.8),(1324.3,1226),(1325,1231)],5.5),'1225,1255':([(1221.8,1245),(1223,1250.5),(1225.2,1254),(1230,1258.6)],5.4),
'1303,967':([(1304,961.5),(1303.6,967),(1303,973)],5.5)}
ROCK={'696,983':[(700,987),(702,987),(703,990),(702,992),(700,991)],'1429,1160':[(1434,1157),(1438,1153),(1440,1154),(1440,1156),(1436,1158)]}
cut=unary_union([LineString(p).buffer(w/2,cap_style=2) for p,w in WAY.values()]);rocks=[Polygon(p) for p in ROCK.values()]
P=lambda G:[p for p in getattr(G,'geoms',[G]) if p.geom_type=='Polygon' and p.area>0]
rings=lambda d:[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in d.split('M')[1:]]
n=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
D=lambda g:' '.join('M'+' L'.join(f'{n(x)},{n(y)}' for x,y in r.coords[:-1])+' Z' for r in[g.exterior,*g.interiors])
els={m[1]:(m[0],m[2]) for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"/>',s)}
nid=[700];oldU=[];newU=[]
clean=lambda g:[q for a in P(g.buffer(-.7,join_style=2).buffer(.7,join_style=2)) for q in P(shapely.set_precision(a.simplify(.7),1))]
FIX=[([(816,1166)],[(815,1165)]),([(1328,1230)],[(1328,1229)]),([(1392,997),(1392,998),(1398,997)],[(1398,997)]),([(1318,971)],[(1317,972),(1315,966),(1318,963),(1319,970)]),([(1305,961),(1301,961)],[(1305,959),(1303,962)]),([(693,882)],[]),([(692,984)],[]),([(1233,1214),(1236,1216)],[(1233,1213),(1235,1214)]),([(700,1048)],[]),([(696,1052)],[])]
def fix(a):
    for x,y in FIX:
        for c,yy in((list(a.exterior.coords[:-1]),y),(list(a.exterior.coords[:-1])[::-1],y)):
            for j in range(len(c)):
                e=c[j:]+c[:j]
                if [tuple(map(int,z)) for z in e[:len(x)]]==x:
                    b=Polygon(yy+e[len(x):])
                    if x==[(1318,971)] and not b.is_valid: b=Polygon(yy[::-1]+e[len(x):])
                    assert b.is_valid,(x,b.wkt);a=b;print('fixed',x);break
            else: continue
            break
    return a
rockzone=unary_union([r.buffer(1.8) for r in rocks])
for i,(t,d) in els.items():
    if 'data-layer="walls"' not in t:continue
    r=rings(d)
    if not d.strip().endswith('Z'):
        if LineString(r[0]).intersects(cut):print('OPEN LINE',i,LineString(r[0]).intersection(cut).wkt[:120])
        continue
    p=Polygon(r[0]).buffer(0);c=cut
    if i in('wall-545','wall-507','wall-663','wall-525','wall-514'): c=cut.union(rockzone)
    if p.area<70 and p.intersection(cut).area<.45*p.area and i not in('wall-548',): 
        if p.intersects(cut): print('small rock left',i,round(p.area),round(p.intersection(cut).area,1))
        continue
    if p.intersection(c).area<.3: continue
    q=sorted((a for a in clean(p.difference(c)) if a.area>=9 and not(a.area<25 and a.distance(unary_union(rocks))<6)),key=lambda a:-a.area);print(i,round(p.area),'->',[(round(a.area),tuple(map(round,a.representative_point().coords[0]))) for a in q])
    q=[fix(a) for a in q]
    new=[]
    for j,a in enumerate(q):
        if j:nid[0]+=1
        new.append(re.sub(r' d="[^"]+"',f' d="{D(a)}"',t).replace(f'id="{i}"',f'id="{i if j==0 else "wall-%d"%nid[0]}"'))
    s=s.replace(t,'\n'.join(new));oldU.append(p);newU+=q
for r in rocks:
    nid[0]+=1;g='west-plain' if r.centroid.x<930 else 'east-plain'
    e=f'<path id="wall-{nid[0]}" class="rm-s-wall" data-layer="walls" d="{D(r)}"/>'
    k=s.index(f'<g id="{g}"');k=s.index('</g>',k);s=s[:k]+e+'\n'+s[k:];newU.append(r)
O=unary_union(oldU);N=unary_union(newU);back=O.difference(N)
t,d=els['wall-604'];d2=d.replace('808,1117 L806,1131 L809,1131 L809,1128','808,1117 L808,1125 L809,1127');assert d2!=d,d
s=s.replace(t,t.replace(d,d2));back=back.union(Polygon([(808,1117),(806,1131),(809,1131),(809,1128),(809,1127),(808,1125)]))
# the ground round the Tor's foot belongs to the plain, the ledges and the top stay floors of their own (remark ways-darker)
import sys;sys.path[:0]=['.','scratch']
import numpy as np,measure
from scipy import ndimage as nd
f,k,o=measure.heights('land',1240,1014,1392,1192);fin=np.isfinite(f)
h=nd.gaussian_filter(np.where(fin,f,0),1.2)/np.maximum(nd.gaussian_filter(fin.astype(float),1.2),1e-6)
m=nd.binary_opening((h<-18.6)&fin,np.ones((3,3)))
low=unary_union(P(measure.mask_polygon(m,k,o))).buffer(.1).simplify(.12)
tb=re.search(r'<g id="parradamo-tor"[^>]*>(.*?)</g>',s,re.S)[1];rows=[];ground=[];seen=set();num=430
for m_ in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"/>',tb):
    r=rings(m_[2]);p=Polygon(r[0],[q for q in r[1:] if len(q)>2]).buffer(0);ground.append(p.intersection(low))
    for q in sorted((q for a in P(p.difference(low)) for q in P(shapely.set_precision(a,.1))),key=lambda q:-q.area):
        if q.area<1.2: ground.append(q.buffer(.05)) if q.distance(low)<.2 else None;continue
        i=m_[1]
        if i in seen:num+=1;i=f'floor-{num}'
        seen.add(i);rows.append(f'<path id="{i}" class="rm-f-floor_field" data-layer="floor-L0" d="{D(q)}"/>')
s=s.replace(tb,'\n'+'\n'.join(rows)+'\n');back=unary_union([back,*ground]);print('tor floors',len(rows),'ground given to the plain',round(unary_union(ground).area))
for g in('west-plain','east-plain'):
    b=re.search(rf'<g id="{g}"[^>]*>.*?</g>',s,re.S)[0];fl=[(m[1],m[0],rings(m[2])) for m in re.finditer(r'<path id="(floor-[^"]+)"[^>]* d="([^"]+)"/>',b)]
    pol={i:Polygon(r[0],[q for q in r[1:] if len(q)>2]).buffer(0) for i,_,r in fl}
    U=unary_union([*pol.values(),back.intersection(box(500,700,930,1400) if g[0]=='w' else box(930,700,1600,1400))]).buffer(.06,join_style=2).buffer(-.06,join_style=2).difference(N)
    ps=sorted((q for q in P(shapely.set_precision(U,.1)) if q.area>=6),key=lambda q:-q.area);out=[];used=set()
    for q in ps:
        q=Polygon(q.exterior,[r for r in q.interiors if Polygon(r).area>.6])
        c=sorted(((pol[i].intersection(q).area,i) for i in pol if i not in used),reverse=True)
        i=c[0][1] if c and c[0][0]>1 else f'floor-{(180 if g[0]=="w" else 280)+len(out)}';used.add(i)
        out.append(f'<path id="{i}" class="rm-f-floor_field" data-layer="floor-L0" d="{D(q)}"/>')
    rest=re.sub(r'<path id="floor-[^"]+"[^>]*/>\n?','',b);h=rest.index('>')+1
    s=s.replace(b,rest[:h]+'\n'+'\n'.join(out)+rest[h:]);print(g,'floor pieces',len(fl),'->',len(ps),[round(q.area) for q in ps])
open('out/drawing.svg','w').write(s)
