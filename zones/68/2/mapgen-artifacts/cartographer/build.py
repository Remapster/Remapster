import re
from shapely.geometry import LineString, Polygon, Point
from shapely.ops import polygonize, unary_union
from lxml import etree
W={}
for m in re.finditer(r'id="wall-(t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    W[m[1]]=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[2])]
def ix(k,p): return W[k].index(p)
walls={} # id -> (area, class, pts, closed)
WEST,MID,EAST='north-western-chambers','central-tunnels','eastern-chambers'
def w(i,a,p,closed=False,cls='rm-s-wall'): walls[i]=(a,cls,p,closed)
a=W['tc9ace']; i=a.index((663,1045)); j=a.index((678,1079))
pool=[(654,1049),(650,1056),(650,1061),(654,1066),(657,1073),(665,1077)]
w('wall-tc9ace',WEST,[(551,1024)]+a[1:i+1]+pool+a[j:-1]+[(640,1177)])
w('ledge-pool-shore',WEST,a[i:j+1],cls='rm-s-water_edge')
w('wall-t812a4',WEST,[(640,1191)]+W['t812a4'][1:])
a=W['t9ad6b']; w('wall-t9ad6b',WEST,[(628,864),(632,869)]+a[a.index((637,870)):-1]+[(537,1024)])
w('wall-tf488e',WEST,W['tf488e'],True)
a=W['t4358a']; w('wall-t4358a',WEST,[(793,893)]+a[a.index((793,901)):-1]+[(628,864)])
a=W['t18d9b']; w('wall-t18d9b',WEST,a[1:-1]+[(768,1178)])
w('wall-t67344',MID,[(987,1107)]+W['t67344'][:-1]+[(960,1113)])
w('wall-ta3499',MID,W['ta3499'][:-1]+[(985,1152)])
a=W['tf31ca']; w('wall-tf31ca',MID,[(999,1152)]+a[1:a.index((1049,1276))+1]+[(1049,1280)])
a=W['td06dd']; w('wall-td06dd',MID,[(1062,1280)]+a[a.index((1061,1271)):])
a=W['t74d83']; w('wall-t74d83',EAST,[(1191,840)]+a[a.index((1191,849)):])
a=W['td8a6f']; w('wall-td8a6f',MID,[(1178,840)]+a[a.index((1179,845)):])
w('wall-t27022',MID,[(1113,893),(1117,906),(1115,915),(1109,920)])
a=W['t9a7cc']; w('wall-t9a7cc',MID,a[:a.index((806,897))+1]+[(806,893)])
w('wall-t32b1e',MID,W['t32b1e'],True)
w('wall-tb5d03',MID,W['tb5d03'],True)
a=W['t763b2']; w('wall-t763b2',MID,[(1172,985)]+a[1:-2]+[(1179,980)],True)
w('wall-t0f4f0',EAST,W['t0f4f0'],True)
a=W['ted1e2']; i=a.index((1256,983)); j=a.index((1238,1005))
w('wall-ted1e2',EAST,a[:i+1],True)
w('wall-auto-loop',MID,[(1238,1003)]+a[j+1:],True)
w('wall-t8c3a2',MID,W['t8c3a2']+[(948,999),(958,1004),(970,1002)])
w('wall-tae427',MID,[(1002,1007) if p==(1002,1010) else p for p in W['tae427']]+[(1034,1000)])
w('wall-teac6c',MID,W['teac6c']+[(1171,1124)])
w('ledge-auto1',MID,[(1115,915),(1115,924),(1126,936),(1133,940)])
w('ledge-auto2',MID,[(1179,980),(1180,988),(1191,1001),(1195,1002)])
w('ledge-ted1e2',MID,[(1256,983),(1254,989),(1242,1001),(1238,1003)])
w('ledge-auto4',MID,[(987,1107),(987,1116),(999,1129),(1008,1130)])
w('ledge-td82e5',MID,[(1194,1239),(1190,1246),(1181,1253),(1176,1255)])
w('ledge-tf47e2',EAST,[(1437,980),(1435,984),(1431,987),(1429,995)])
w('ledge-6',EAST,[(1250,1093),(1243,1098),(1239,1104),(1232,1112),(1229,1121),(1234,1128),(1242,1135),(1250,1140),(1259,1138)])
w('ledge-7',EAST,[(1363,911),(1370,908),(1377,909),(1385,915),(1394,924),(1392,934),(1386,943),(1379,952),(1374,955)])
# pillars: centre, radius (px), from the rings in the height map
PIL=[(1202,1087,5),(1217,1127,4),(1287,1138,5),(1270,1152,4),(1213,1169,5),(1327,893,5),(1431,931,5),(1400,954,4),(1422,971,5)]
for n,(x,y,r) in enumerate(PIL,2):
    w(f'wall-{n}',EAST,[(x-2,y-r),(x+2,y-r),(x+r,y-2),(x+r,y+2),(x+2,y+r),(x-2,y+r),(x-r,y+2),(x-r,y-2)],True)
w('wall-ta8101',EAST,W['ta8101'],True)
# the loops need their shared points
def put(i,p,after):
    P=walls[i][2]; P.insert(P.index(after)+1,p)
put('wall-t0f4f0',(1429,995),(1403,991))
cuts=[[(537,1024),(551,1024)],[(640,1177),(640,1191)],[(768,1178),(768,1189)],[(960,1113),(960,1125)],[(985,1152),(999,1152)],[(1178,1280),(1189,1280)],[(793,893),(806,893)],[(1178,840),(1191,840)],[(1049,1280),(1062,1280)]]
ls=[LineString(p+[p[0]] if c else p) for _,_,p,c in walls.values()]+[LineString(c) for c in cuts]
# floor: faces that hold a probe point; only the pool shore and ledges split it
faces=list(polygonize(unary_union(ls)))
import json
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
walk=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
poolf=[f for f in faces if f.contains(Point(660,1060))][0]
fl=[]
for f in faces:
    share=f.intersection(walk).area/f.area
    if f is poolf: continue
    if share>.4 and f.area>150: fl.append(f)
    print(round(f.area),[round(x) for x in f.bounds],round(share,2),len(f.interiors), 'FLOOR' if share>.4 else '')
def d(r,closed=True):
    r=list(r); r=r[:-1] if closed and r[0]==r[-1] else r
    return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in r)+(' Z' if closed else '')
def fd(p):
    return ' '.join(d(r.coords) for r in [p.exterior,*p.interiors])
ctx={ 'passage-west-chamber':(WEST,[(537,1024),(551,1024),(551,1060),(537,1060)]),
 'passage-south-chamber-west':(WEST,[(640,1177),(640,1191),(604,1191),(604,1177)]),
 'passage-south-chamber-east':(WEST,[(768,1178),(768,1189),(804,1189),(804,1178)]),
 'passage-centre-west':(MID,[(960,1113),(960,1125),(924,1125),(924,1113)]),
 'passage-centre-south':(MID,[(985,1152),(999,1152),(999,1188),(985,1188)]),
 'passage-south':(MID,[(1178,1280),(1189,1280),(1189,1316),(1178,1316)]),
 'exit-north-west':(WEST,[(793,893),(793,883),(797,865),(797,860),(808,860),(808,868),(804,880),(806,893)]),
 'exit-north-east':(MID,[(1178,840),(1177,828),(1177,817),(1181,803),(1192,803),(1188,818),(1191,836),(1191,840)]),
 'exit-south':(MID,[(1049,1280),(1049,1293),(1053,1313),(1065,1313),(1060,1295),(1062,1280)])}
src=open('drawing.svg').read()
head=src[:src.index('</defs>')+7]
out=[head]; n=0
pid={'ledge-auto1':'ledge-1','ledge-auto2':'ledge-2','ledge-auto4':'ledge-4','wall-auto-loop':'wall-1','ledge-pool-shore':'ledge-5'}
out.append('<g id="cave-floor" data-name="Cave floor">')
for f in fl:
    n+=1; out.append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{fd(f)}"/>')
out.append('</g>')
for ar,nm in ((WEST,'North-western chambers'),(MID,'Central tunnels'),(EAST,'Eastern chambers')):
    out.append(f'<g id="{ar}" data-name="{nm}">')
    for k,(a,p) in ctx.items():
        if a==ar: n+=1; out.append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="context"{' data-covered="no"' if k.startswith('exit') else ''} d="{d(p)}"/>')
    for i,(a,c,p,cl) in walls.items():
        if a==ar: out.append(f'<path id="{pid.get(i,i)}" class="{c}" data-layer="walls" d="{d(p,cl)}"/>')
    out.append('</g>')
out.append('</svg>\n')
open('out/drawing.svg','w').write('\n'.join(out))
