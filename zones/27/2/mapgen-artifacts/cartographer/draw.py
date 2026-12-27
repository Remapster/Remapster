from shapely.geometry import Polygon,LineString,box,MultiLineString,Point
from shapely.ops import unary_union,linemerge
import re
def P(*p): return Polygon(p)
def hall(x0,y0,x1,y1,c=40):
    return P((x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c))
def rel(cx,cy,sx,sy,horiz):   # canonical: vertical tunnel, inward = +a, into hall = +b
    def f(a,b):
        if horiz: a,b=b,a
        return (cx+sx*a,cy+sy*b)
    return f
jambs={}
def open_(cx,cy,sx,sy,horiz,area=None):
    f=rel(cx,cy,sx,sy,horiz)
    if area: jambs.setdefault(area,[]).extend([[f(30,10),f(45,25)],[f(10,30),f(25,45)]])
    return P(f(0,-2),f(0,20),f(10,30),f(30,10),f(26,6),f(26,-2))
def ladder(cx,cy,sx,sy,horiz):
    f=rel(cx,cy,sx,sy,horiz)
    return P(f(0,-2),f(0,10),f(15,25),f(26,14),f(26,-2))
def room(cx,cy):
    a,b=32,26
    return unary_union([box(cx-a,cy-b,cx+a,cy+b),box(cx-b,cy-a,cx+b,cy+a)])
A=[] # (id,name,shape)
def area(i,n,*s): A.append((i,n,unary_union(s)))
WH=(371,755,525,909); BH=(627,755,909,909); FH=(1139,755,1293,1037)
SW=(371,1139,525,1293); SB=(627,1139,909,1293)
area('north-hall','North Hall',hall(499,499,653,653))
area('west-hall-north','West Hall, north',hall(*WH))
area('pit-hall-north','Pit Hall, north',hall(*BH))
area('west-hall-south','West Hall, south',hall(*SW))
area('pit-hall-south','Pit Hall, south',hall(*SB))
area('south-hall','South Hall',hall(499,1395,653,1549))
area('pit-hall-east','Pit Hall, east',hall(*FH))
area('north-east-hall','North-East Hall',hall(1395,499,1549,653))
area('south-east-hall','South-East Hall',hall(1395,1139,1549,1293))
area('tunnels-north-west','Tunnels, north-west',
  box(499,653,525,755),open_(499,653,1,-1,0),open_(525,755,-1,1,0,'west-hall-north'),
  box(627,653,653,755),open_(653,653,-1,-1,0),open_(627,755,1,1,0,'pit-hall-north'),
  box(525,883,627,909),open_(525,909,-1,-1,1,'west-hall-north'),open_(627,909,1,-1,1,'pit-hall-north'))
area('tunnels-south-west','Tunnels, south-west',
  box(499,1293,525,1395),open_(525,1293,-1,-1,0,'west-hall-south'),open_(499,1395,1,1,0),
  box(627,1293,653,1395),open_(627,1293,1,-1,0,'pit-hall-south'),open_(653,1395,-1,1,0),
  box(525,1139,627,1165),open_(525,1139,-1,1,1,'west-hall-south'),open_(627,1139,1,1,1,'pit-hall-south'))
area('crossing','Crossing',room(896,1024),
  box(883,909,909,993),open_(909,909,-1,-1,0,'pit-hall-north'),
  box(883,1055,909,1139),open_(909,1139,-1,1,0,'pit-hall-south'))
area('gate-room-west','Gate Room, west',room(640,1024),box(602,1011,610,1037),box(576,1018,604,1030),box(671,1011,865,1037))
area('upper-room-west','Upper Room, west',room(384,1024),box(414,1011,422,1037),box(420,1018,448,1030),
  box(243,1011,353,1037),box(243,1011,269,1165),box(243,1139,371,1165),ladder(371,1139,1,1,1))
area('upper-tunnels','Upper Tunnels',room(1152,640).difference(box(1110,600,1139,614)),box(883,627,1121,653),box(883,627,909,755),ladder(909,755,-1,1,0),
  box(1011,627,1037,781),box(1011,755,1139,781),ladder(1139,755,1,1,1),
  box(1139,499,1165,610),box(1139,499,1293,525),box(1267,499,1293,653),box(1267,627,1395,653),ladder(1395,653,1,-1,1))
area('sewer-north','Sewer, north',room(1280,256),box(1267,286,1293,372),box(1204,371,1484,397),box(1395,396,1421,499),open_(1395,499,1,1,0,'north-east-hall'))
area('sewer-middle','Sewer, middle',room(1024,896),box(1011,926,1037,1228),box(927,1011,1012,1037),room(1280,1152),
  box(1036,1139,1250,1165),box(1139,1037,1165,1140),open_(1139,1037,1,-1,0,'pit-hall-east'))
area('sewer-east','Sewer, east',open_(1293,755,-1,1,1,'pit-hall-east'),box(1293,755,1396,781),box(1395,692,1421,909),box(1395,883,1524,909),
  box(1523,692,1549,1100),box(1548,755,1677,781),box(1651,670,1677,781),room(1664,640),
  box(1548,1011,1634,1037),room(1664,1024),box(1694,1011,1702,1037),box(1700,1018,1728,1030))
area('tunnel-south-east','Tunnel, south-east',open_(1293,1037,-1,-1,1,'pit-hall-east'),box(1293,1011,1421,1037),box(1395,1011,1421,1139),open_(1395,1139,1,1,0))
area('passage-west','Passage to map 1, west',ladder(909,1293,-1,-1,1),box(909,1267,960,1293))
area('passage-east','Passage to map 1, east',ladder(1395,1293,1,-1,1),box(1344,1267,1395,1293))
oct_=lambda x,y:P((x-13,y-39),(x+13,y-39),(x+39,y-13),(x+39,y+13),(x+13,y+39),(x-13,y+39),(x-39,y+13),(x-39,y-13))
def half(cx,cy,d): # flat side at 13 px from the bridge's middle
    L=[(13,-39),(77,-39),(103,-13),(103,13),(77,39),(13,39)]
    return Polygon([(cx+u*d[0]+v*d[1],cy+u*d[1]+v*d[0]) for u,v in L])
pits={'west-hall-north':[oct_(448,832)],'west-hall-south':[oct_(448,1216)],'north-east-hall':[oct_(1472,576)],
 'pit-hall-north':[half(768,832,(-1,0)),half(768,832,(1,0))],'pit-hall-south':[half(768,1216,(-1,0)),half(768,1216,(1,0))],
 'pit-hall-east':[half(1216,896,(0,-1)),half(1216,896,(0,1))],
 'upper-tunnels':[P((1120,614),(1139,614),(1139,633),(1152,633),(1152,640),(1165,640),(1165,647),(1152,647),(1152,653),(1145,653),(1145,640),(1132,640),(1132,621),(1120,621))]}
doors={'gate-room-west':[[(864,1011),(864,1016)],[(864,1032),(864,1037)]],
 'sewer-middle':[[(1139,1056),(1144,1056)],[(1160,1056),(1165,1056)]],
 'sewer-east':[[(1312,755),(1312,760)],[(1312,776),(1312,781)]]}
context={'passage-west':box(960,1267,1000,1293),'passage-east':box(1304,1267,1344,1293)}
mouths=[LineString([(960,1267),(960,1293)]),LineString([(1344,1267),(1344,1293)])]
halls=unary_union([a[2] for a in A[:9]])
used=Polygon();parts=[]
for i,n,s in A:
    s=s.difference(used); used=used.union(s); parts.append((i,n,s))
whole=used
def pts(c): return ' '.join(f'{round(x)},{round(y)}' for x,y in c)
def dpath(c,close=0):
    c=[(round(x),round(y)) for x,y in c]
    if close:c=c[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if close else '')
B=box
bed=unary_union([
 # middle sewer and crossing
 B(998,870,1050,922),B(1018,920,1030,1228),B(930,1018,1020,1030),B(1020,1146,1256,1158),B(1146,1094,1158,1150),B(1254,1126,1306,1178),
 P((883,1024),(896,1011),(934,1011),(934,1037),(928,1037),(928,1050),(922,1050),(922,1056),(909,1056),(909,1062),(883,1062)),
 P((890,1060),(902,1060),(902,1150),(893,1162),(893,1175),(884,1184),(864,1164),(873,1155),(882,1155),(890,1147)),
 # north sewer
 B(1254,230,1306,282),B(1274,280,1286,380),B(1204,378,1484,390),B(1402,388,1414,445),
 # east sewer
 B(1350,762,1404,774),B(1402,692,1414,902),B(1410,890,1532,902),B(1530,692,1542,1100),B(1540,762,1670,774),B(1658,664,1670,774),
 P((1645,627),(1683,627),(1683,653),(1696,653),(1696,666),(1645,666),(1645,653),(1638,653),(1638,634),(1645,634)),
 B(1540,1018,1606,1030)])
# open where steps lead in, and along the walls of the hall's arch
steps=[LineString(c) for c in ([(1146,1094),(1158,1094)],[(1402,445),(1414,445)],[(1350,762),(1350,774)],[(1606,1018),(1606,1030)],[(1683,653),(1696,653)],[(873,1155),(864,1164),(884,1184),(893,1175)])]
bl=bed.boundary
for m in steps: bl=bl.difference(m.buffer(.01))
bl=bl.difference(whole.boundary.buffer(.01))
wb=whole.boundary
for m in mouths: wb=wb.difference(m)
import itertools,shapely
SH=hall(*SB)
C=itertools.count(1)
nf=lambda:next(C)
k=0;e=0;out=[]
for i,n,s in parts:
    ph=unary_union(pits.get(i,[Polygon()])); fl=s.difference(ph).simplify(0)
    g=[f'<g id="{i}" data-name="{n}">']
    for q,p in enumerate(getattr(fl,'geoms',[fl])):
        if p.area<4: print('sliver',i,p.area);continue
        d=dpath(p.exterior.coords,1)+''.join(' '+dpath(r.coords,1) for r in p.interiors)
        g.append(f'<path id="floor-{nf()}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>')
    if i in context: g.append(f'<path id="floor-{nf()}" class="rm-f-floor_built" data-layer="context" d="{dpath(context[i].exterior.coords,1)}"/>')
    w=wb.intersection(s.boundary)
    w=linemerge([x for x in getattr(w,'geoms',[w]) if x.geom_type=='LineString'])
    L=[list(x.simplify(0).coords) for x in getattr(w,'geoms',[w])]+jambs.get(i,[])+doors.get(i,[])
    for c in L:
        k+=1; g.append(f'<path id="wall-{k}" class="rm-s-wall_built" data-layer="walls" d="{dpath(c,c[0]==c[-1])}"/>')
    for p in pits.get(i,[]):
        k+=1; g.append(f'<path id="wall-{k}" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="{dpath(p.exterior.coords,1)}"/>')
    w=Polygon().boundary if i=='pit-hall-south' else bl.intersection(s.union(SH) if i=='crossing' else s)
    w=linemerge([shapely.set_precision(x,.01) for x in getattr(w,'geoms',[w]) if x.geom_type=='LineString' and x.length>1])if w.length>1 else MultiLineString()
    for x in getattr(w,'geoms',[w]):
        e+=1;c=list(x.simplify(.1).coords); g.append(f'<path id="ledge-{e}" class="rm-s-water_edge" data-layer="walls" d="{dpath(c,c[0]==c[-1])}"/>'); print(i,e,dpath(c))
    out+=g+['</g>']
src=re.sub(r'<g .*</g>\s*','',open('drawing.svg').read(),flags=re.S)
open('out/drawing.svg','w').write(src.replace('</svg>','\n'.join(out)+'\n</svg>'))
print(k,'walls',len(parts),'areas',whole.geom_type,whole.is_valid,len(whole.interiors))
