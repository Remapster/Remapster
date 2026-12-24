import re,json
from shapely.geometry import *
from shapely.ops import unary_union,linemerge
from shapely import set_precision
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def d(pts,close=False): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in pts)+(' Z' if close else '')
# drawn lines
dr=open('drawing.svg').read(); lines=[];
for m in re.finditer(r'<path[^>]*>',dr):
    t=m.group(0); dd=re.search(r'\sd="([^"]+)"',t)
    if not dd or 'class="rm-f' in t: continue
    for sub in dd.group(1).split('M')[1:]:
        pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',sub)]
        if 'Z' in sub: pts.append(pts[0])
        if len(pts)>1: lines.append(LineString(pts))
walls=unary_union(lines)
import subprocess
fl=re.search(r'<path[^>]*id="floor-1"[^>]*>',dr).group(0)
from shapely import symmetric_difference
floor=Polygon()
for sub in re.search(r'\sd="([^"]+)"',fl).group(1).split('M')[1:]:
    pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',sub)]
    if len(pts)>2: floor=floor.symmetric_difference(Polygon(pts).buffer(0))
out={k:[] for k in 'northern-field fort fountains brutus-field dietmund-field exits'.split()}
def add(a,s): out[a].append(s)
# sea: the coast of the game map, a strip 76 px wide
coast=P("""60,558 84,554 114,542 136,550 162,528 204,515 244,530 256,554 296,558 320,590 339,606 364,596 386,606 444,612 514,610 584,622 626,608 654,618 704,604 749,586 766,546 794,530 802,512 849,510 874,500 902,510 936,494 1004,496 1070,480 1100,480 1120,484 1165,498 1180,518 1222,510 1270,512 1305,498 1345,494 1390,504 1414,512 1445,512 1490,494 1530,466 1560,472 1615,462 1600,494 1572,529 1560,569 1520,599 1505,612 1505,636 1520,650 1555,656 1540,684 1538,714 1545,764 1550,834 1568,894 1588,929 1572,974 1600,1025 1615,1030 1615,1055 1652,1090 1638,1130 1600,1155 1572,1200 1588,1275 1550,1295 1510,1345 1508,1362 1460,1405 1450,1440 1400,1465 1352,1510 1362,1550 1355,1580 1390,1600 1420,1612 1460,1605 1484,1625 1470,1660 1472,1705 1460,1735 1410,1765 1375,1805 1358,1845 1360,1865 1315,1900 1270,1940 1225,1988""")
coast=[coast[0]]+[(round(a[0]*t+b[0]*(1-t)),round(a[1]*t+b[1]*(1-t))) for a,b in zip(coast,coast[1:]) for t in (.75,.25)]+[coast[-1]]
W=76
seaside=Polygon(coast+[(1984,1988),(1984,60),(60,60)]).buffer(0)
sea=seaside.intersection(LineString(coast).buffer(W)).intersection(box(64,64,1984,1984))
sea=max(sea.geoms,key=lambda g:g.area) if sea.geom_type!='Polygon' else sea
sea=sea.simplify(1.5)
add('northern-field','<path id="water.bastore-sea" data-layer="water" class="rm-f-water" d="%s"/>'%' '.join(d(list(r.coords)[:-1],1) for r in [sea.exterior,*sea.interiors]))
add('northern-field','<path id="coast" data-layer="decorations" class="rm-s-detail" d="%s"/>'%' '.join(d(g.coords) for g in LineString(coast).intersection(box(64,64,1984,1984)).difference(unary_union([box(1071,470,1108,490),box(1410,500,1450,520),box(1496,606,1512,640)])).geoms))
# ponds
for a,i,s in [('fountains','fountain-of-promises',"561,1178 559,1190 564,1203 559,1226 570,1231 583,1231 593,1226 591,1213 595,1203 604,1199 615,1199 625,1195 623,1182 612,1169 595,1172 583,1167 565,1168"),
 ('fountains','fountain-of-partings',"529,1364 527,1370 532,1389 527,1399 530,1412 541,1423 551,1423 561,1418 557,1395 561,1382 559,1374 548,1361 537,1361"),
 ('fountains','west-pond',"680,1202 689,1210 694,1210 698,1204 698,1199 694,1191 686,1191"),
 ('brutus-field','east-pond',"1318,1260 1320,1271 1326,1274 1336,1267 1336,1261 1328,1254 1322,1254")]:
    c0=Polygon(P(s)).representative_point()
    h=next(Polygon(r) for r in floor.interiors if Polygon(r).contains(c0))
    sm=lambda g:(lambda p:'M%g,%g'%((p[-1][0]+p[0][0])/2,(p[-1][1]+p[0][1])/2)+''.join(' Q%d,%d %g,%g'%(*q,(q[0]+r[0])/2,(q[1]+r[1])/2) for q,r in zip(p,p[1:]+p[:1]))+' Z')([(round(x),round(y)) for x,y in list(g.exterior.coords)[:-1]])
    add(a,f'<path id="water.{i}" data-layer="water" class="rm-f-pond" d="{sm(h.buffer(2,join_style=2).simplify(1))}"/>')
    add(a,f'<path id="water.{i}-edge" data-layer="decorations" class="rm-s-water_edge" d="{sm(h.simplify(1))}"/>')
# landmarks
c=''.join(f'<rect class="rm-s-building rm-f-paper" x="{x-4}" y="{y-4}" width="8" height="8"/>' for x in(1318,1338) for y in(870,890))
add('fort','<g id="campaign-fort" data-layer="landmarks">'+c+'<rect class="rm-s-building" x="1325" y="877" width="6" height="6"/></g>')
add('fountains','<path id="stone-gatehouse" data-layer="landmarks" class="rm-s-building" d="M540,1156 L530,1146 L539,1137 L549,1147"/>')
# trail
main=P("1265,752 1240,756 1200,752 1145,753 1135,765 1132,778 1105,783 1085,788 1062,783 1040,785 1038,808 1020,815 1007,835 1005,845 980,855 970,873 960,878 925,878 915,888 908,908 882,920 880,970 882,1025 875,1035 853,1045 850,1060 858,1070 875,1078 888,1102 910,1108 912,1155 918,1168 940,1175 948,1195 975,1205 982,1227 1005,1238 1008,1285 980,1295 970,1322 955,1329 943,1329 945,1380 942,1435 952,1455 1005,1458 1015,1485 1065,1488 1077,1510 1100,1520 1105,1605 1132,1618 1138,1645")
br=P("943,1329 850,1329")
tl=unary_union([LineString(main),LineString(br)])
band=tl.buffer(4,cap_style=2,join_style=1,quad_segs=2)
add('northern-field','<path id="trail.band" data-layer="decorations" class="rm-f-paper" d="%s"/>'%' '.join(d(list(r.coords)[:-1],1) for r in [band.exterior,*band.interiors]))
ends=unary_union([Point(q).buffer(4.3) for q in (main[0],main[-1],br[-1])])
E=linemerge(band.boundary.difference(ends)) if True else 0
for k,g in enumerate(getattr(E,'geoms',[E])):
    if g.length>9: add('northern-field',f'<path id="trail.edge-{k+1}" data-layer="decorations" class="rm-s-trail" d="{d(g.simplify(.4).coords)}"/>')
# stencils
S=json.load(open('style/stencils.json'));boxes=[]
SH={'conifer':[(16,2),(27,31),(30,41),(17,55),(15,55),(2,41),(5,31)],
'mountain':[(2,78),(24,36),(32,46),(58,8),(80,40),(92,24),(118,78)],'hill':[(3,32),(17.6,3),(33,31)]}
def st(a,i,k,x,y,m=0,gap=0,layer='decorations',find=0):
    w,h=S[k]['size_px'];ax,ay=S[k]['anchor_px']
    best=None
    for dx in range(-find,find+1,2):
        for dy in range(-find,find+1,2):
            b=Polygon([(x+dx-ax+u,y+dy-ay+v) for u,v in SH[k]]);q=b.buffer(m)
            if (not b.within(floor) if k=='conifer' else b.intersects(floor)) or q.intersects(walls) or (k=='conifer' and b.buffer(1).intersects(band)) or any(q.intersects(o) for o in boxes): continue
            r=dx*dx+dy*dy
            if best is None or r<best[0]: best=(r,x+dx,y+dy,b)
    if not best: print('no room',i,k,x,y);return
    if best[0]>0: print(i,'moved',best[1]-x,best[2]-y)
    boxes.append(best[3].buffer(3))
    add(a,f'<use id="{i}" data-layer="{layer}" href="#rm-{k}" x="{best[1]-ax}" y="{best[2]-ay}" width="{w}" height="{h}"/>')
for n,(k,x,y) in enumerate([('mountain',995,992),('mountain',1125,996),('mountain',1207,1050),('mountain',1268,1158),('mountain',1376,1128),('hill',1230,970),('hill',1300,1085),('hill',1420,1050),('hill',1460,1040),('hill',1440,1100),('hill',1330,1052),
 ('hill',829,1200),('hill',762,1222),
 ('hill',929,786),('hill',902,826),('hill',945,820),('hill',922,848),('hill',1184,818),('hill',1160,846),('hill',1206,848),('hill',1184,880),('hill',930,1050),('hill',972,1070),('hill',1012,1096),('hill',1052,1094),('hill',1090,1062),('hill',1015,1046),('hill',1055,1040),('hill',850,1235),('hill',888,1235),('hill',835,1278),('hill',874,1284),('hill',916,1280)],1):
    st('brutus-field' if n<=11 else 'northern-field',f'range.{n}',k,x,y,4,0,'decorations',30)
trees="""1195,740 1249,725 1280,765 1225,785 1151,795 1120,770 1020,805 1080,830 1044,850 993,890 960,860 892,900 861,955 902,1000 856,1035 905,1095 855,1115 930,1150 952,1172 1000,1225 958,1245 985,1285 1035,1290 925,1322 869,1370 975,1370 925,1405 962,1440 1060,1480 1002,1510 980,1550 1055,1550 1130,1575 1080,1610 1150,1620 1115,1665"""
for n,(x,y) in enumerate(P(trees),1):
    # shift crown centre: anchor is the foot
    a='fort' if y<800 and x>1085 else 'northern-field' if y<1160 else 'dietmund-field' if y>1340 else 'brutus-field'
    st(a,f'tree.{n}','conifer',x,y+6,2,0,'decorations',40)
t=open('decor.svg').read()
for a,l in out.items(): t=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+''.join('  '+z+'\n' for z in l),t)
open('out/decor.svg','w').write(t)
