import re,math
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import polygonize,unary_union
d=open('drawing.svg').read()
lines=[]
for m in re.finditer(r'<path id="(wall-[^"]+)"[^>]*? d="([^"]*)"',d):
    p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    lines.append(LineString(p))
polys=list(polygonize(unary_union(lines)))
def at(x,y): return min((p for p in polys if p.contains(Point(x,y))),key=lambda p:p.area)
M=LineString([(2,78),(12,60),(24,36),(44,26),(58,8),(70,28),(80,40),(92,24),(104,44),(118,78),(2,78)])
H=LineString([(3,32),(13,12),(17.6,3),(26,20),(33,30.4),(3,32)])
from shapely.affinity import translate
out={}
def put(area,kind,i,x,y):
    ax,ay={'mountain':(60,78),'hill':(18,32)}[kind]; w,h={'mountain':(120,80),'hill':(36,34)}[kind]
    s=translate(M if kind=='mountain' else H,x-ax,y-ay)
    try:
        r=at(x,y-10); gap=r.exterior.distance(s) if r.contains(s) else -1
    except ValueError: gap=-9
    if gap<4: print('TIGHT',i,kind,x,y,round(gap,1))
    out.setdefault(area,[]).append(f'<use id="{i}" data-layer="decorations" href="#rm-{kind}" x="{x-ax}" y="{y-ay}" width="{w}" height="{h}"/>')
G={
'rock-north':('canyon',[('h',1006,596),('h',986,622),('h',1026,620),('h',1006,650)]),
'rock-nw':('canyon',[('h',787,750)]),
'rock-west':('canyon',[('h',856,786),('h',834,815),('h',874,812),('h',892,838),('h',850,844)]),
'rock-cove':('canyon',[('h',771,848),('h',792,878)]),
'rock-mid':('canyon',[('h',1066,878),('h',1056,912),('h',1132,908),('h',1080,940),('h',1112,938),('h',1150,936)]),
'rock-southwest':('southwest-heights',[('h',712,1036),('h',756,1038),('m',746,1100),('h',712,1132),('h',736,1154)]),
'rock-pass-west':('ahropahgo-pass',[('h',920,1262),('m',886,1318),('h',870,1378),('h',900,1368)]),
'rock-pass-main':('ahropahgo-pass',[('h',1058,1172),('m',1050,1262),('h',1132,1268),('h',977,1230),('h',1028,1290),('h',1280,1301),('h',984,1382),('h',1030,1366),('h',1236,1366),('h',1266,1352),('h',1250,1410)]),
'rock-pass-south':('ahropahgo-pass',[('m',1106,1468),('h',1034,1456),('h',1184,1456),('h',1121,1502)]),
}
for g,(a,l) in G.items():
    for n,(k,x,y) in enumerate(l,1): put(a,'hill' if k=='h' else 'mountain',f'{g}-{n}',x,y)
# crag, mirrored about x=1168
L=[(1168,658),(1162,672),(1159,686),(1149,686),(1152,694),(1158,702),(1144,710),(1138,718),(1130,720),(1124,714),(1120,699),(1114,706),(1113,727),(1121,734),(1121,752),(1114,754),(1109,743),(1105,752),(1101,775),(1106,784),(1113,782),(1120,774),(1162,774),(1164,784),(1168,790)]
R=[(2336-x,y) for x,y in L[-2:0:-1]]
P=lambda q:' L'.join(f'{x},{y}' for x,y in q)
c=[f'<path id="crag-of-mea" data-layer="landmarks" class="rm-s-building rm-f-building" d="M{P(L+R)} Z"/>',
 f'<path id="crag-of-mea-inner" data-layer="landmarks" class="rm-s-building" d="M{P([(1138,718),(1137,740),(1130,757)])} M{P([(1198,718),(1199,740),(1206,757)])}"/>']
# road: centre line; paper band all along, dashes 4 px each side where there are no banks
road=[(841,590),(844,604),(847,617),(846,636),(850,650),(864,656),(877,664),(881,679),(878,692),(880,708),(888,718),(909,723),(925,719),(950,722),(966,724),(975,734),(976,752),(976,783),(976,810),(976,838),(978,852),(975,872),(960,880),(946,886),(942,904),(928,912),(908,911),(886,914),(879,924),(880,940),(880,960),(881,980),(882,1002),(896,1006),(908,1012),(912,1030),(924,1038),(946,1040),(992,1039),(1003,1043),(1007,1054),(1007,1070),(1007,1120),(1002,1132),(992,1137),(974,1137)]
branch=[(1007,1070),(1040,1069),(1080,1072),(1120,1071),(1150,1072),(1182,1070)]
def off(p,s): 
    g=LineString(p).parallel_offset(4,s,join_style=2); q=[(round(x),round(y)) for x,y in g.coords]
    return q
def band(p,w=8):
    g=LineString(p).buffer(w/2,cap_style=2,join_style=2).simplify(.4); return [(round(x),round(y)) for x,y in g.exterior.coords][:-1]
rd=[]
u=unary_union([LineString(x).buffer(4,cap_style=2,join_style=2) for x in (road,branch)])
led=[]
for m in re.finditer(r'<path id="(ledge-[^"]+)"[^>]*? d="([^"]*)"',d):
    led.append(LineString([tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]))
# the banks stay whole: the band keeps clear of their lines
u=u.difference(unary_union(led).buffer(2.6,join_style=2)).simplify(.6)
parts=[]
for g in getattr(u,'geoms',[u]):
    g=g.buffer(-1).buffer(1,join_style=2)
    parts+=[h for h in getattr(g,'geoms',[g]) if h.area>60]
for k,g in enumerate(parts,1):
    rd.append(f'<path id="road-band-{k}" data-layer="decorations" class="rm-f-paper" d="M{P([(round(x),round(y)) for x,y in g.exterior.coords][:-1])} Z"/>')
    print('band',k,g.bounds,round(g.area))
def seg(a,b): return road[road.index(a):road.index(b)+1]
segs=[seg((841,590),(847,617)),seg((950,722),(976,783)),seg((908,911),(880,940)),seg((946,1040),(974,1137)),branch]
n=0
for q in segs:
    for s in('left','right'):
        l=LineString(off(q,s))
        # leave the junction open
        if q is branch: l=l.difference(box(1000,1060,1011,1080))
        elif q[-1]==(974,1137): l=l.difference(box(1008,1066,1020,1075))
        for g in getattr(l,'geoms',[l]):
            n+=1; rd.append(f'<path id="road-edge-{n}" data-layer="decorations" class="rm-s-trail" d="M{P([(round(x),round(y)) for x,y in g.coords])}"/>')
out['canyon']=rd+out['canyon']+c
s=open('decor.svg').read()
for a,l in out.items():
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m[1]+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s)
