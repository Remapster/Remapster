import re
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
P=lambda s:[tuple(map(int,q.split(','))) for q in s.split()]
S=lambda c:'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in c)
t=open('drawing.svg').read()
def R(l,closed=False):
    o=[] if closed else [l[0]]
    n=len(l)
    for i in range(n if closed else n-1):
        a,b=l[i],l[(i+1)%n]
        if closed or i>0: o.append((round(.75*a[0]+.25*b[0]),round(.75*a[1]+.25*b[1])))
        if closed or i<n-2: o.append((round(.25*a[0]+.75*b[0]),round(.25*a[1]+.75*b[1])))
    if not closed:o.append(l[-1])
    return [q for i,q in enumerate(o) if i==0 or q!=o[i-1]]
# shore lines; consecutive ones of a pond meet on the wall
N_top=P('1013,362 1016,357 1021,352 1030,350 1037,350 1048,352 1053,357 1057,360')
N_east=P('1060,376 1056,383 1064,390 1065,400 1068,411 1074,421 1071,428 1065,438 1072,446 1071,457 1073,463')
N_south=P('1038,491 1033,490 1030,485 1029,477 1025,474 1015,473 1003,466 999,457 998,441 996,430 990,421')
N_top,N_east,N_south=map(R,(N_top,N_east,N_south))
wallE=P('1073,463 1069,475 1062,482 1050,487 1038,491'); wallW=P('990,421 984,409 986,398 995,385 998,371 1013,362')
ponds={
'north':dict(area='north-chamber',floor='floor-1',ring=N_top+P('1060,376')+N_east[1:]+wallE[1:]+N_south[1:]+wallW[1:-1],lines=[N_top,N_east,N_south],isl=[]),
'g5':dict(area='pool-chamber',floor='floor-4',lines=[P('914,597 908,592 903,589 899,583 895,582 891,583 888,586 884,595 870,608 864,620 847,634 845,640 847,644 851,646 864,648 868,654 866,659'),P('866,659 874,656 880,650 883,642 881,634 878,625 889,626 896,620 904,612 911,604 914,597')],isl=[P('886,604 892,601 896,600 898,602 895,610 890,613 887,612 885,608')]),
'h8':dict(area='north-hall',floor='floor-2',lines=[P('1066,1042 1070,1038 1075,1031 1081,1028 1082,1023 1081,1019 1078,1016 1069,1012 1056,998 1043,992 1040,989 1030,975 1024,973 1020,975 1018,980 1016,991 1008,996 1004,998'),P('1004,998 1010,1003 1014,1008 1021,1011 1030,1010 1036,1006 1040,1006 1039,1016 1043,1023 1051,1029 1056,1037 1066,1042')],isl=[P('1052,1014 1056,1013 1060,1014 1064,1023 1062,1026 1054,1023 1051,1017')]),
'i11':dict(area='south-loop',floor='floor-4',lines=[P('1112,1390 1107,1392 1101,1401 1095,1404 1094,1409 1096,1413 1107,1420 1120,1434 1130,1439 1137,1441 1146,1457 1152,1459 1157,1456 1160,1447 1160,1438 1164,1434 1172,1433'),P('1172,1433 1166,1429 1162,1424 1155,1421 1147,1423 1139,1426 1138,1420 1136,1413 1130,1406 1121,1399 1115,1393 1112,1390')],isl=[P('1112,1408 1114,1406 1122,1410 1125,1414 1123,1418 1119,1419 1116,1417'),P('1156,1434 1154,1438 1150,1440 1146,1438 1144,1434 1146,1430 1150,1428 1154,1430')]),
}
for p in ponds.values():
    if 'ring' not in p: p['lines']=[R(l) for l in p['lines']]
    p['isl']=[R(i,True) for i in p['isl']]
new={};num=30
for n,p in ponds.items():
    ring=p.get('ring') or p['lines'][0]+p['lines'][1][1:-1]
    g=Polygon(ring); assert g.is_valid,n
    for i in p['isl']: assert g.contains(Polygon(i)),(n,i); g=g.difference(Polygon(i))
    print(n,round(g.area/10.24),'sq yalm')
    new.setdefault(p['floor'],[]).append(g)
    out='';k=0
    for l in p['lines']+[i+[i[0]] for i in p['isl']]:
        num+=1;print(n,num);out+=f'<path id="wall-{num}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="{S(l[:-1])+" Z" if l[0]==l[-1] else S(l)}"/>\n'
    i=t.index('<g id="%s"'%p['area']);j=t.index('</g>',i);t=t[:j]+out+t[j:]
for f,gs in new.items():
    m=re.search(r'(id="%s"[^>]* d=")([^"]+)'%f,t)
    r=[Polygon(P(q.replace('M','').replace('L','').strip())) for q in m.group(2).split('Z') if q.strip()]
    F=r[0]
    for h in r[1:]: F=F.difference(h)
    assert F.is_valid
    for g in gs: F=F.difference(g)
    d=' '.join(S(c.coords[:-1])+' Z' for a in getattr(F,'geoms',[F]) if a.area>1 for c in [a.exterior,*a.interiors])
    print(f,[round(a.area/10.24,1) for a in getattr(F,'geoms',[F])])
    t=t[:m.start(2)]+d+t[m.end(2):]
open('out/drawing.svg','w').write(t)
