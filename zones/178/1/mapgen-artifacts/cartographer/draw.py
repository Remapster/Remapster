import re, math
from shapely.geometry import Polygon, LineString, MultiLineString, box, Point
from shapely.ops import unary_union, linemerge, substring
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def off(c,p): return [(c[0]+x,c[1]+y) for x,y in p]
def circ(c,r,n,ph=0.5): return [(round(c[0]+r*math.cos(2*math.pi*(i+ph)/n)),round(c[1]+r*math.sin(2*math.pi*(i+ph)/n))) for i in range(n)]
EX=lambda p:(2048-p[0],p[1])            # west to east
SW=lambda p:(p[1]-128,2048-p[0])        # north-west arm to south-west arm
SO=lambda p:(p[0]+320,2112-p[1])        # north-west entrance hall to the south one
DN=lambda p:(p[0],p[1]+384)             # north room to south room
T=lambda f,ps:[[f(q) for q in p] for p in ps]
A={}; NAME={}
def area(k,name,ps): A[k]=ps; NAME[k]=name
hall=[[(635,583),(645,583),(645,610),(654,614),(663,624),(668,637),(668,714),(664,725),(656,732),(624,732),(616,725),(612,714),(612,637),(617,624),(626,614),(635,610)],
      ]
stub=[(612,667),(605,667),(597,660),(597,656),(587,656),(587,665),(599,677),(612,677)]
cor=[rect(666,667,718,677)]
ovA=[[(731,706),(721,696),(716,684),(716,660),(720,650),(728,641),(736,638),(744,641),(752,650),(758,661),(758,683),(751,696),(741,706)]]
long=[[(731,704),(741,704),(741,718),(748,728),(748,808),(741,818),(741,834),(731,834),(731,818),(724,808),(724,728),(731,718)]]
ovB=[[(731,830),(721,840),(715,852),(715,876),(720,886),(728,895),(736,898),(744,895),(752,886),(757,876),(757,852),(751,840),(741,830)]]
ramp=[[(718,858),(704,858),(697,854),(686,852),(675,855),(665,864),(662,875),(662,896),(682,896),(682,884),(686,877),(698,874),(704,870),(718,870)]]
link=[[(755,856),(768,856),(787,856),(808,877),(808,932),(816,940),(816,960),(804,955),(792,942),(792,880),(784,872),(768,872),(755,872)]]
quad=[(0,-77),(9,-76),(16,-71),(21,-61),(32,-60),(45,-55),(55,-45),(60,-32),(61,-21),(71,-16),(76,-9)]
rot=lambda p:(-p[1],p[0])
q=quad;ros=[]
for i in range(4): ros+=q; q=[rot(p) for p in q]
nlink=[[(888,933),(905,932),(918,920),(1003,920),(1014,932),(1020,950),(1000,950),(1003,941),(998,936),(922,936),(917,941),(918,955),(888,955)]]
nroom=[[(1014,933),(1034,933),(1045,941),(1051,950),(1052,964),(1048,975),(1038,984),(1024,988),(1010,984),(1000,975),(996,964),(997,950),(1003,941)]]
for s,f in (('west',lambda p:p),('east',EX)):
    W=s.capitalize()
    area('hall-north-'+s,'North-'+s+' entrance hall',T(f,hall+cor))
    area('ovals-north-'+s,'North-'+s+' oval rooms',T(f,ovA+long+ovB))
    area('ramp-'+s,W+' ramp',T(f,ramp))
    area('rosette-north-'+s,'North-'+s+' great hall',T(f,[off((864,992),ros)]+link))
    area('side-'+s,W+' round room',T(f,[circ((800,1120),30,16),
        [(824,1112),(848,1112),(856,1104),(856,1055),(872,1055),(872,1193),(860,1207),(845,1205),(856,1191),(856,1136),(848,1128),(824,1128)]]))
    up=[(804,1284),(804,1271),(796,1268),(790,1259),(788,1248),(790,1237),(796,1228),(804,1225),(804,1209),(809,1198),(819,1190),(832,1187),(845,1190),(853,1197),(864,1202),(860,1207),(860,1215),(870,1230),(893,1253),(893,1290),(830,1290)]
    area('rosette-south-'+s,'South-'+s+' great hall',T(f,[off((864,1312),ros),up]+T(SW,[[(755,856),(768,856),(787,856),(808,877),(808,924),(792,924),(792,880),(784,872),(768,872),(755,872)]])))
    area('ovals-south-'+s,'South-'+s+' oval rooms',T(f,T(SW,ovA+long+ovB)))
    area('hall-south-'+s,'South-'+s+' entrance hall',T(f,T(SW,hall+cor)))
c1=[[(1040,981),(1048,987),(1048,1020),(1051,1025),(1061,1025),(1064,1020),(1064,982),(1050,965)]]
area('north-room','North room',nlink+T(EX,nlink)+nroom+c1)
area('south-room','South room',[rect(936,1304,1003,1320),rect(1045,1304,1112,1320),
   [(1000,1304),(1003,1304),(1014,1317),(1020,1334),(1000,1334),(1003,1325),(998,1320)],
   T(EX,[[(1000,1304),(1003,1304),(1014,1317),(1020,1334),(1000,1334),(1003,1325),(998,1320)]])[0]]+T(DN,nroom)+
   [[(1040,1365),(1048,1371),(1048,1405),(1051,1410),(1051,1430),(1046,1435),(986,1435),(986,1445),(1052,1445),(1061,1436),(1061,1410),(1064,1405),(1064,1366),(1050,1349)]])
area('hall-south','South entrance hall',T(SO,hall))
ov=[(-5,-33),(-15,-24),(-20,-12),(-20,12),(-16,22),(-8,31),(0,34),(8,31),(16,22),(20,12),(20,-12),(15,-24),(5,-33)]
def oct_(c): return off(c,[(-8,-4),(-4,-8),(4,-8),(8,-4),(8,4),(4,8),(-4,8),(-8,4)])
ringO=[(921,1070),(930,1057),(943,1048),(1105,1048),(1118,1057),(1127,1070),(1127,1234),(1118,1247),(1105,1256),(943,1256),(930,1247),(921,1234)]
ringI=[(937,1073),(946,1064),(1102,1064),(1111,1073),(1111,1231),(1102,1240),(946,1240),(937,1231)]
R=Polygon(ringO,[ringI])
for cx,cy in((1056,1056),(992,1248)):
    R=R.difference(box(cx-30,cy-9,cx+30,cy+9))
    for s in(-1,1): R=R.union(Polygon([(cx+s*31,cy-8),(cx+s*25,cy-5),(cx+s*17,cy-5),(cx+s*17,cy+5),(cx+s*25,cy+5),(cx+s*31,cy+8)]))
P=[off((1056,1056),ov),off((992,1248),ov)]
for y in(1104,1136,1168,1200): P+=[oct_((948,y)),oct_((1100,y)),rect(935,y-4,942,y+4),rect(1106,y-4,1113,y+4)]
for x in(976,1008): P+=[oct_((x,1037)),rect(x-4,1043,x+4,1050)]
for x in(1040,1072): P+=[oct_((x,1267)),rect(x-4,1254,x+4,1261)]
area('ring','Inner ring',P)
circle=circ((1024,1152),29,20); pil=circ((1024,1152),9,10)
C=Polygon([(987,1215),(984,1211),(984,1176),(988,1167),(997,1160),(1014,1150),(1016,1168),(1006,1174),(1000,1178),(1000,1211),(997,1215),(997,1220),(987,1220)])
SP=unary_union([Polygon(circle),C]).difference(Polygon(pil))
area('spiral','Central spiral',[])
G={k:unary_union([Polygon(p) for p in v]) if v else None for k,v in A.items()}
G['ring']=G['ring'].union(R); G['spiral']=SP
for k,g in G.items(): assert g.is_valid and g.geom_type=='Polygon',(k,g.geom_type)
pit=[(809,1357),(814,1356),(819,1359),(821,1364),(819,1367),(811,1372),(808,1375),(808,1380),(803,1386),(795,1387),(789,1381),(789,1373),(796,1368),(801,1368),(804,1365)]
for k,p in(('rosette-south-west',pit),('rosette-south-east',T(EX,[pit])[0])): G[k]=G[k].difference(Polygon(p))
U=unary_union(list(G.values())); print(U.geom_type,len(U.interiors))
# openings: exits, ramps; the pits' mouths belong to the pits
opens=[rect(634,582,646,584),rect(661.8,895.6,682.2,897)]
opens=opens+T(EX,opens)+T(SW,opens[:1])+T(EX,T(SW,opens[:1]))+T(SO,opens[:1])
def rnd(cs):
    o=[]
    for x,y in cs:
        p=(int(math.floor(x+.5)),int(math.floor(y+.5)))
        if not o or o[-1]!=p:o.append(p)
    return o
def lines(g): return [g] if g.geom_type=='LineString' else [x for x in getattr(g,'geoms',[]) if x.geom_type=='LineString']
B=U.simplify(.7).boundary
cut=unary_union([LineString([p[0],p[1],p[2],p[3],p[0]]).convex_hull for p in opens]+[Polygon(p).buffer(.3) for p in (pit,T(EX,[pit])[0])])
B=B.difference(cut)
out={}; rest=B
for k,g in G.items():
    z=g.buffer(1.0); part=rest.intersection(z); rest=rest.difference(z)
    m=linemerge(lines(part)) if len(lines(part))>1 else part
    out[k]=[LineString(rnd(l.coords)).simplify(.6) for l in lines(m) if len(rnd(l.coords))>1]
print('left',rest.length)
D=lambda r:'M'+' L'.join(f'{x},{y}' for x,y in r)
def poly(g): 
    s=''
    for r in[g.exterior]+list(g.interiors): s+=D(rnd(LineString(r.coords).simplify(.4).coords)[:-1])+' Z '
    return s.strip()
ctx={'hall-north-west':[rect(635,545,645,583)],'ramp-west':[rect(662,896,682,932)]}
ctx['hall-north-east']=T(EX,ctx['hall-north-west']);ctx['ramp-east']=T(EX,ctx['ramp-west'])
ctx['hall-south-west']=T(SW,ctx['hall-north-west']);ctx['hall-south-east']=T(EX,ctx['hall-south-west']);ctx['hall-south']=T(SO,ctx['hall-north-west'])
s=open('out/drawing.svg').read(); head=s[:s.index('</defs>')+7]
n=[0,0]; o=[head]
def fl(d,l,x=''):
    n[0]+=1; o.append(f'<path id="floor-{n[0]}" class="rm-f-floor_built" data-layer="{l}"{x} d="{d}"/>')
def wl(d,x=''):
    n[1]+=1; o.append(f'<path id="wall-{n[1]}" class="rm-s-wall_built" data-layer="walls"{x} d="{d}"/>')
for k,g in G.items():
    o.append(f'<g id="{k}" data-name="{NAME[k]}">'); fl(poly(g),'floor-L0')
    if k=='spiral':
        ring=Polygon(circle,[pil]); ne=Polygon([(1024,1152),(1024,1100),(1080,1100),(1080,1148),(1033,1150)])
        fl(poly(ring.intersection(ne)),'floor-L1'); fl(poly(ring.difference(ne)),'floor-L2')
    for c in ctx.get(k,[]): fl(D(c)+' Z','context',' data-covered="no"')
    for l in out[k]:
        c=list(l.coords); c=[(int(x),int(y)) for x,y in c]
        wl(D(c[:-1])+' Z' if c[0]==c[-1] else D(c))
    if k=='spiral': o.append('<path id="ledge-1"  class="rm-s-wall_built" data-layer="walls" d="M1033,1149 L1042,1147 L1053,1147"/>')
    if k.startswith('hall'):
        f={'hall-north-west':lambda p:p,'hall-north-east':EX,'hall-south-west':SW,'hall-south-east':lambda p:EX(SW(p)),'hall-south':SO}[k]
        i=61+['hall-north-west','hall-north-east','hall-south-west','hall-south-east','hall-south'].index(k); st=[f(p) for p in stub]
        o.append(f'<path id="floor-{i}" class="rm-f-floor_built" data-layer="floor-L0" d="{D(st)} Z"/>')
        o.append(f'<path id="wall-{i}" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d="{D(st)}"/>')
        for side in ([(612,633),(620,637),(631,640)],[(668,633),(660,637),(649,640)]):
            n.append(0); o.append(f'<path id="ledge-{len(n)}" class="rm-s-wall_built" data-layer="walls" d="{D([f(p) for p in side])}"/>')
    if k=='rosette-south-west': wl(D(pit)+' Z')
    if k=='rosette-south-east': wl(D(T(EX,[pit])[0])+' Z')
    o.append('</g>')
open('out/drawing.svg','w').write('\n'.join(o)+'\n</svg>\n'); print(n)
import json
W=unary_union([Polygon(r[0],r[1:]).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties'].get('kind')=='walkable' for r in([f['geometry']['coordinates']] if f['geometry']['type']=='Polygon' else f['geometry']['coordinates'])])
for t,d in(('data floor not drawn',W.difference(U)),('drawn without data',U.difference(W))):
    d=d.buffer(-1.5).buffer(1.5); print(t,[(round(g.area),[round(v) for v in g.bounds]) for g in getattr(d,'geoms',[d]) if g.area>12])
