import subprocess,re,json
from lxml import etree
from shapely.geometry import *
from shapely.ops import unary_union
from shapely import wkt
S='{http://www.w3.org/2000/svg}'
t=etree.parse('drawing.svg')
def pts(d):
    subs=[];cur=[]
    for c,a in re.findall(r'([MLHVZz])([^MLHVZzA-Za-z]*)',d):
        n=[float(v) for v in re.findall(r'-?[\d.]+',a)]
        if c=='M': cur=[];subs.append(cur)
        if c in 'ML': cur+= list(zip(n[::2],n[1::2]))
        elif c=='H': cur+=[(v,cur[-1][1]) for v in n]
        elif c=='V': cur+=[(cur[-1][0],v) for v in n]
        else: cur.append(cur[0])
    return subs
assert not any(re.search('[a-yCQAS]',p.get('d')) for p in t.iter(S+'path') if (p.get('id')or'').split('-')[0] in('wall','floor','ledge')), 'curves'
land=[]
for p in t.iter(S+'path'):
    i=p.get('id') or ''
    for s in pts(p.get('d')):
        if len(s)<2: continue
        if i.startswith('floor'): land.append(Polygon(s).buffer(0))
        elif i.startswith('wall'): land.append(LineString(s).buffer(1.2))
far=Polygon([(1318,522),(1440,520),(1560,556),(1650,640),(1700,780),(1712,960),(1700,1180),(1690,1360),(1660,1520),(1580,1650),(1440,1740),(1240,1776),(1020,1770),(820,1720),(710,1640),(660,1560),(634,1470),(622,1400),(612,1358),(640,1300),(660,1210),(1030,1200),(1200,1100),(1380,1000),(1300,900),(1290,700),(1290,656),(1320,640),(1320,560)])
sea=far.difference(unary_union(land))
sea=max(sea.geoms,key=lambda g:g.area)
sea=Polygon(sea.exterior).buffer(1.5,join_style=2).simplify(1) # islets are floor over it
def d(r): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.coords)[:-1])+' Z'
print(sea.bounds,len(sea.exterior.coords),sea.area)
from shapely.geometry import LineString as L
main=[(622,913),(640,912),(651,917),(656,928),(660,938),(670,944),(684,945),(700,942),(725,946),(760,945),(774,941),(782,931),(785,912),(786,894),(791,884),(802,880),(840,880),(880,880),(898,881),(908,886),(913,898),(920,908),(932,912),(1000,912),(1060,911),(1090,912),(1101,919),(1105,932),(1112,942),(1126,945),(1160,944),(1240,943),(1263,946)]
north=[(1263,946),(1265,912),(1265,878)]
south=[(1263,946),(1264,985),(1268,999),(1280,1007),(1316,1008),(1325,1016),(1328,1032),(1328,1100),(1329,1120),(1335,1131),(1348,1136),(1408,1136),(1420,1141),(1425,1156),(1432,1165),(1444,1168),(1462,1170)]
br=[(1006,912),(1007,935),(1008,980),(1010,997),(1018,1006),(1030,1009),(1040,1018),(1044,1031),(1054,1039),(1080,1041),(1120,1039),(1131,1043),(1136,1054),(1138,1074)]
def sm(l):
    for _ in range(1):
        o=[l[0]]
        for a,b in zip(l,l[1:]): o+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        l=o+[l[-1]]
    return l
B=[L(main),L(north),L(south),L(br)]
band=unary_union([b.buffer(4,cap_style=2,join_style=1) for b in B]+[Point(1263,946).buffer(4)]).simplify(.5)
ends=unary_union([Point(p).buffer(4.6) for p in(main[0],north[-1],south[-1],br[-1])])
from shapely.ops import linemerge
rings=[band.exterior,*band.interiors]
edge=unary_union([L(r.coords) for r in rings]).difference(ends)
edge=linemerge(edge) if edge.geom_type!='LineString' else edge
edges=[g for g in getattr(edge,'geoms',[edge]) if g.length>12]
def ld(g): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in g.coords)
G={}
def add(a,x): G.setdefault(a,[]).append(x)
add('peninsula',f'<path id="water.sea" data-layer="water" class="rm-f-water" d="{d(sea.exterior)}"/>')
add('peninsula',f'<path id="trail.band" data-layer="decorations" class="rm-f-paper" d="{d(band.exterior)}"/>')
for k,g in enumerate(edges,1): add('peninsula',f'<path id="trail.edge{k}" data-layer="decorations" class="rm-s-trail" d="{ld(g)}"/>')
def st(n,x,y,i,layer='landmarks'):
    s=json.load(open('style/stencils.json'))[n];a,z=s['anchor_px'],s['size_px']
    add('peninsula',f'<use id="{i}" data-layer="{layer}" href="#rm-{n}" x="{x-a[0]}" y="{y-a[1]}" width="{z[0]}" height="{z[1]}"/>')
M=[('hill',795,784),('hill',813,814),('hill',797,840),
 ('hill',1014,814),('mountain',936,826),('hill',905,850),('hill',1028,848),('hill',1000,880),
 ('hill',848,944),('hill',965,980),('mountain',895,1010),('hill',782,1002),('hill',815,1002),('hill',796,1030),('hill',926,1036)]
for k,(n,x,y) in enumerate(M,1): st(n,x,y,f'hills.{k}')
add('peninsula','<path id="outpost" data-layer="landmarks" class="rm-f-building rm-s-building" d="M633,923 L646,923 L646,934 L633,934 Z"/>')
add('peninsula','<path id="lighthouse" data-layer="landmarks" class="rm-s-building rm-f-paper" d="M1473,1180 L1478,1160 L1483,1151 L1487,1143 L1492,1151 L1498,1160 L1504,1180"/>')
add('peninsula','<path id="lighthouse.ridge" data-layer="landmarks" class="rm-s-decoration" d="M1487,1146 L1490,1158 L1487,1170"/>')
add('peninsula','<path id="ridge.west" data-layer="decorations" class="rm-s-decoration" d="M585,1165 L597,1147 L605,1152 L612,1140 L622,1148 L633,1156"/>')
s=open('decor.svg').read()
s=re.sub(r'(<g id="[^"]*"[^>]*>\n)(?:<(?:path|use)[^>]*/>\n)*',r'\1',s)
for a,x in G.items(): s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(x)+'\n',s)
s=s.replace('class="rm-f-building rm-s-building"','class="rm-s-building rm-f-building"')
open('out/decor.svg','w').write(s)
# labels
J=json.load(open('scratch/labels.start.json'));E={l['id'].split(':')[1]:l for l in J['labels']}
def ex(k,anchor,ang,length,off,al,va,note,gap=8,wrap=None,**kw):
    e=E[k];e['anchor']={'map':anchor};e['arrow']={'angle':ang,'gap':gap,'length':length}
    e['label'].update(offset=off,align=al,valign=va)
    if wrap: e['label']['wrap']=wrap
    e['note']=note;e.update(kw)
ex('z3a0',[449,866],180,64,[-88,16],'right','middle','gamemap: printed at (225, 858)',wrap=230)
ex('z3a8',[812,1224],180,72,[-216,176],'right','middle','gamemap: printed at (440, 1280); moved south, with a leader to the mouth of the way at the beach, as neither the land north of the way nor the shore west of it has room',wrap=320,leader={'points':[[0,40],[-136,176]],'shape':'straight','start':'arrow'})
del E['z3a8']['arrow']
ex('z3a2',[1181,1192],90,28,[-7,44],'center','top','gamemap: printed at (1190, 1236)')
ex('z3a4',[709,672],180,60,[-80,0],'right','middle','exits: the game map does not name this exit',wrap=400)
ex('z3a6',[1374,776],270,40,[-144,-146],'right','middle','exits: the game map does not name this exit; moved off the sea, with a leader',wrap=420,leader={'points':[[-24,0],[-128,-146]],'shape':'straight','start':'arrow'})
del E['z3a6']['arrow']
N=[{"id":"outpost","type":"building","anchor":{"map":[630,932]},"label":{"text":"Outpost","offset":[-116,70],"align":"right","valign":"middle"},"leader":{"points":[[-70,70]],"shape":"straight","start":"none"},"note":"gamemap: printed at (430, 1003)"},
{"id":"mighoya-dunes","type":"region","anchor":{"map":[1345,862]},"label":{"text":"Mighoya Dunes","offset":[165,-6],"align":"center","valign":"middle"},"note":"gamemap: printed at (1510, 856)"},
{"id":"khoonta-dunes","type":"region","anchor":{"map":[950,1180]},"label":{"text":"Khoonta Dunes","offset":[-112,100],"align":"left","valign":"middle","wrap":130},"note":"gamemap: printed at (905, 1290)"},
{"id":"kibubu-lighthouse","type":"region","anchor":{"map":[1488,1165]},"label":{"text":"Kibubu Lighthouse","offset":[54,-10],"align":"left","valign":"middle","wrap":150},"note":"gamemap: printed at (1650, 1152)"},
{"id":"gugru-blue","type":"water_name","anchor":{"map":[1158,1664]},"label":{"text":"Gugru Blue","offset":[0,0],"align":"center","valign":"middle","wrap":90},"note":"gamemap: printed at (1158, 1666)"}]
J['labels']+=N
json.dump(J,open('out/labels.json','w'),indent=1)
