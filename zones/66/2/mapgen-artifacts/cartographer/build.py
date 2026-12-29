import json,re
from shapely.geometry import Polygon,LineString,box
g=json.load(open('walkable.geojson'))
f=[x for x in g['features'] if x['properties']['level']==0][0]['geometry']
c=f['coordinates']; c=c[0] if f['type']=='MultiPolygon' else c
R=[[(round(x),round(y)) for x,y in r] for r in c]
R=[r[:-1] if r[0]==r[-1] else r for r in R]
def arc(r,a,b):
    # each ring's points from a to b in ring order
    i,j=r.index(a),r.index(b)
    return r[i:j+1] if i<=j else r[i:]+r[:j+1]
def simp(p,t=1.1):
    return [(int(x),int(y)) for x,y in LineString(p).simplify(t).coords]
o=R[0]
E1,E2=(1344,933),(1344,923); W1,W2=(1152,923),(1152,933); N1,N2=(869,896),(859,896)
south=simp(arc(o,N2,E1)); north=simp(arc(o,E2,W1)); mid=simp(arc(o,W2,N1))
block=[r for r in R[1:] if (1226,1059) in r][0]
loop=[r for r in R[1:] if r is not block][0]
edge=[(1259,1047),(1258,1052),(1255,1056),(1248,1056),(1240,1053),(1232,1059),(1226,1059)]
assert set(edge)<=set(block),[p for p in edge if p not in block]
a=arc(block,(1226,1059),(1259,1047)); 
if (1248,1056) in a: a=arc(block[::-1],(1226,1059),(1259,1047))
cell=simp(a)
pit=edge+[(1227,1053),(1229,1047),(1231,1041),(1238,1039),(1242,1035),(1246,1034),(1251,1037),(1255,1041)]
loop=simp(loop+[loop[0]])
P=lambda s:[tuple(map(int,q.split(','))) for q in s.split()]
ledges=[P(s) for s in (
 '739,1000 740,996 742,992 744,989 744,982 735,969 735,952 732,947 732,940 740,940 745,934 749,926 758,926 762,928 772,928 780,926 781,924 788,924 788,932 793,937 802,941 802,951 800,956 800,972 797,980 794,989 794,993 798,997 803,998 810,997 817,991 837,991 842,990 851,990 855,1000 860,1004 868,1004 868,1011 865,1014 864,1030 866,1034 866,1043 858,1046 852,1052 852,1060 844,1060 841,1058 829,1056 823,1049 817,1046 808,1043 801,1040',
 '803,1052 796,1048 790,1048 778,1057 758,1058 750,1058 741,1044 732,1044 732,1035 736,1031 736,1021 743,1017 747,1010 747,1003 749,999 752,994',
 '735,952 738,948 749,948 754,945 755,932 762,928',
 '780,926 781,944 784,947 796,947 800,956',
 '837,991 844,996 845,1006 848,1011 860,1011 865,1014',
 '864,1030 861,1036 849,1037 845,1041 844,1055 841,1058',
 '736,1031 738,1036 749,1036 755,1040 755,1052 758,1058',
 '800,972 794,975 790,982 784,989 781,995 787,1002 793,1004 800,1010 806,1011 812,1009 815,1002 817,991')]
br=[(748,910,761,926,'x',750,758),(778,910,791,924,'x',781,788),(715,937,732,950,'y',940,947),(802,940,820,953,'y',942,950),
 (839,975,852,990,'x',842,851),(868,1001,885,1014,'y',1004,1011),(866,1031,885,1044,'y',1034,1043),(715,1034,732,1047,'y',1035,1044),
 (748,1058,761,1075,'x',750,758),(842,1060,855,1080,'x',844,852)]
outer=south+north+mid
floorpoly=Polygon(outer,[cell+edge[1:-1],loop[:-1]]); assert floorpoly.is_valid
d=lambda p,z=False:'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
S={'caves':[],'cavern':[],'pit':[]}; n={'floor':0,'wall':0,'ledge':0}
def add(ar,kind,layer,cls,dd,extra=''):
    n[kind]+=1; S[ar].append(f'<path id="{kind}-{n[kind]}" data-layer="{layer}" class="{cls}" {extra}d="{dd}"/>')
F='rm-f-floor_field'
cellring=(cell+edge[1:-1])
add('caves','floor','floor-L0',F,d(outer,1)+' '+d(cellring,1)+' '+d(loop[:-1],1),'fill-rule="evenodd" ')
for p in ([N1,N2,(859,862),(869,862)],[W1,W2,(1118,933),(1118,923)],[E1,E2,(1378,923),(1378,933)]): add('caves','floor','context',F,d(p,1))
for w in (south,north,mid,loop[:-1]): add('caves','wall','walls','rm-s-wall',d(w,w==loop[:-1]))
add('pit','wall','walls','rm-s-wall',d(cell))
add('pit','wall','walls','rm-s-wall',d(pit,1),'data-pit="1" ')
for l in ledges: add('cavern','ledge','walls','rm-s-wall',d(l))
from shapely.geometry import Point
from shapely.ops import nearest_points
W=[LineString(w) for w in (south,north,mid,loop,cell)]
for q in ('1173,1068 1177,1066 1186,1064','1195,1108 1190,1111 1182,1112','1302,1003 1306,1001 1314,1000','1302,1045 1306,1047 1314,1048','1046,1067 1047,1062 1048,1055'):
    q=P(q); w=min(W,key=lambda w:w.distance(Point(q[0]))); e=nearest_points(w,Point(q[0]))[0]
    q[0]=(round(e.x),round(e.y)); print(q); add('caves','ledge','walls','rm-s-wall',d(q))
for x0,y0,x1,y1,ax,p,q in br:
    b=box(x0,y0,x1,y1).intersection(floorpoly)
    if b.geom_type!='Polygon': b=max(b.geoms,key=lambda k:k.area)
    add('cavern','floor','floor-L1',F,d([(round(x),round(y)) for x,y in b.exterior.coords[:-1]],1))
    for v in (p,q):
        l=LineString([(v,y0-1),(v,y1)] if ax=='x' else [(x0-1,v),(x1,v)]).intersection(b)
        add('cavern','wall','walls-hidden','rm-s-wall',d([(round(x),round(y)) for x,y in l.coords]))
s=open('out/drawing.svg').read(); head=s[:s.index('</defs>')+7]
names={'caves':'Caves','cavern':'Cavern','pit':'Pit'}
open('out/drawing.svg','w').write(head+'\n'+''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in S.items())+'</svg>\n')
print(n,[len(x) for x in (south,north,mid,loop,cell)])
