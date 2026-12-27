import json,re
from shapely.geometry import shape,Polygon as P,LineString as L,box,Point
from shapely.ops import unary_union as U,linemerge
g=json.load(open('walkable.geojson'))['features']
base=U([shape(f['geometry']).buffer(0) for f in g if f['properties']['piece']==0 or f['properties']['level']>0]).buffer(.6)
def snap(p): return P([(round(x),round(y)) for x,y in p])
B=dict(b1=[(925,1077),(932,1077),(933,1087),(938,1097),(931,1100),(926,1090)],
 b2=[(1116,1062),(1123,1062),(1123,1078),(1129,1089),(1121,1092),(1117,1080)],
 b3=[(1071,1125),(1083,1123),(1096,1116),(1100,1122),(1088,1129),(1072,1131)],
 b4=[(1140,1114),(1155,1113),(1168,1115),(1168,1122),(1154,1121),(1140,1121)],
 b5=[(1013,1316),(1019,1317),(1016,1335),(1010,1334)])
R=dict(
 north=[(828,1047),(832,1038),(839,1034),(846,1037),(852,1043),(850,1048),(845,1052),(835,1052)],
 south=[(819,1067),(824,1063),(831,1064),(837,1069),(842,1077),(842,1084),(832,1086),(823,1083),(819,1076)],
 scaffold_n=[(1002,1094),(1004,1088),(1011,1082),(1018,1080),(1028,1082),(1034,1089),(1035,1097),(1030,1102),(1018,1105),(1006,1102)],
 scaffold_s=[(1002,1140),(1003,1130),(1006,1121),(1010,1117),(1020,1114),(1027,1117),(1032,1126),(1032,1135),(1037,1140),(1037,1150),(1000,1150),(998,1142)],
 plank=[(1124,1078),(1129,1072),(1137,1070),(1146,1073),(1150,1079),(1155,1082),(1154,1094),(1148,1099),(1136,1098),(1129,1093),(1129,1089)],
 east=[(1202,1031),(1206,1025),(1221,1023),(1232,1032),(1234,1047),(1231,1060),(1224,1070),(1214,1069),(1208,1060),(1206,1050),(1208,1042)])
hull=[(1010,1327),(1018,1325),(1026,1328),(1031,1336),(1031,1346),(1026,1354),(984,1405),(970,1413),(955,1400),(956,1391),(961,1383)]
junk=[[(1063,1106),(1067,1111),(1075,1119),(1078,1124),(1083,1123),(1096,1116),(1094,1096),(1063,1096)],
 [(1147,1121),(1170,1122),(1170,1135),(1151,1135),(1147,1128)],
 [(817,1032),(838,1022),(842,1034),(833,1038),(828,1046)],
 [(812,1086),(823,1084),(838,1087),(838,1102),(809,1102)],
 [(819,952),(837,947),(837,962),(819,962)],[(1006,921),(1022,921),(1022,950),(1000,950)],
 [(890,1193),(900,1193),(907,1203),(916,1210),(916,1220),(906,1227),(900,1229),(890,1229)],
 [(898,1024),(916,1033),(911,1037),(905,1043),(898,1043)],
 [(1088,1058),(1097,1061),(1106,1068),(1104,1074),(1088,1074)],
 [(1123,1068),(1129,1072),(1124,1078)],[(932.6,1073),(939,1075),(939,1086),(933.6,1086)],[(1084,886),(1099,890),(1106,895),(1098,902),(1084,902)],[(968,1334),(975,1334),(978,1338),(988,1339),(988,1346),(968,1346)]]
boxes=[(957,942,969,953),(990,951,1002,964),(1075,982,1091,1002),(885,1250,898,1264),(1018,1318,1062,1346),(968,1340,996,1358),(940,1368,966,1420),
 (1214,1069,1242,1092),(1202,1075,1216,1092),(1170,1100,1180,1130)]
a=base.difference(U([P(x) for x in junk]+[box(*b) for b in boxes]+[P(hull).buffer(6)]))
for cut,add in [((725,1078,748,1100),(729,1077,743,1094)),((1080,722,1100,752),(1079,729,1094,742)),((820,785,838,812),(827,794,839,806)),((697,980,711,1004),(696,987,712,998))]:
    a=a.difference(box(*cut)).union(box(*add))
rocks={k:P(v) for k,v in R.items()}; br={k:P(v) for k,v in B.items()}
a=a.difference(U(list(rocks.values())))
a=a.buffer(-2,join_style=2).buffer(2,join_style=2).union(U(list(br.values()))).buffer(.3).buffer(-.3)
if a.geom_type!='Polygon': a=max(a.geoms,key=lambda q:q.area)
a=P(a.exterior,[h for h in a.interiors if P(h).area>16 and (P(h).centroid.x<900 or P(h).area>100)])
a=a.difference(P(hull))
if a.geom_type!='Polygon': a=max(a.geoms,key=lambda q:q.area)
s=a.simplify(1.5); s=P([(round(x),round(y)) for x,y in s.exterior.coords],[[(round(x),round(y)) for x,y in h.coords] for h in s.interiors]).buffer(0)
if s.geom_type!='Polygon': s=max(s.geoms,key=lambda q:q.area)
def ds(q): 
    r=lambda c:'M'+' L'.join(f'{round(x)} {round(y)}' for x,y in list(c.coords)[:-1])+' Z'
    return ' '.join(r(c) for c in [q.exterior,*q.interiors])
def dl(l):
    c=[(round(x),round(y)) for x,y in l.coords]; c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
    if len(c)<2: return None
    z=c[0]==c[-1] and len(c)>3
    return 'M'+' L'.join(f'{x} {y}' for x,y in (c[:-1] if z else c))+(' Z' if z else '')
out={'atoll':[],'wreck':[],'passages':[]}
import collections
cnt=collections.Counter(); ids={}
def el(area,id,layer,cls,d,extra=''):
    k=id.split('-')[0]; k='floor' if k=='context' else k; cnt[k]+=1; ids[id]=f'{k}-{cnt[k]}'; id=ids[id]
    out[area].append(f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"{extra}/>')
F,FB,W,WB='rm-f-floor_field','rm-f-floor_built','rm-s-wall','rm-s-wall_built'
# passages: open mouths, their context floor
ctx=dict(door_1j9=[(729,1094),(743,1094),(743,1126),(729,1126)],door_1jl=[(1094,729),(1126,729),(1126,742),(1094,742)],
 door_1jh=[(1215,985),(1248,985),(1248,998),(1215,998)],door_1jf=[(575,985),(543,985),(543,998),(575,998)],
 door_1jk=[(827,794),(795,794),(795,806),(827,806)],plank_1jb=[(1168,1115),(1200,1116),(1200,1123),(1168,1122)],
 shore_south=[(782,1152),(810,1152),(814,1184),(772,1184)])
el('atoll','floor-atoll','floor-L0',F,ds(s),' fill-rule="evenodd"')
for k,q in br.items(): el('atoll','floor-'+k,'floor-L0',FB,ds(q))
patch=P([(795,1135),(809,1140),(810,1152),(782,1152),(783,1145)])
el('atoll','floor-shore-south','floor-L0',F,ds(patch))
el('wreck','floor-wreck','floor-L0',FB,ds(P(hull)))
for k,c in ctx.items(): el('passages','context-'+k,'context',FB if 'plank' in k else F,ds(P(c)))
stern=[(955,1400),(970,1413),(950,1438),(935,1425)]
el('passages','context-door_1jv','context',FB,ds(P(stern)))
gaps=[L([(729,1094),(743,1094)]),L([(1094,729),(1094,742)]),L([(1216,980),(1216,1003)]),L([(575,980),(575,1003)]),L([(827,794),(827,806)]),L([(1168,1115),(1168,1122)])]
gap=U([q.buffer(1.8,cap_style=2) for q in gaps])
line=U([s.boundary]).difference(gap).difference(P(hull).buffer(1.2))
bz=U([q.buffer(1.1) for q in br.values()])
def parts(x):
    x=linemerge(x) if x.geom_type=='MultiLineString' else x
    return [q for q in getattr(x,'geoms',[x]) if q.geom_type=='LineString' and q.length>2]
for i,q in enumerate(parts(line.difference(bz)),1): 
    d=dl(q); d and el('atoll',f'wall-{i}','walls',W,d)
for i,q in enumerate(parts(line.intersection(bz)),1):
    d=dl(q); d and el('atoll',f'wall-bridge-{i}','walls',WB,d)
for k,q in rocks.items():
    if k=='scaffold_s': continue
    rest=q.boundary.difference(s.buffer(1.6))
    for i,r in enumerate(parts(rest),1):
        r=L([q2 for q2 in r.coords]); d=dl(r)
        if d and r.length>5: el('atoll',f'wall-rock-{k}-{i}'.replace('_','-'),'walls',W,d)
def ln(area,id,pts,cls=W): el(area,id,'walls',cls,'M'+' L'.join(f'{x} {y}' for x,y in pts))
ln('atoll','wall-coast-west',[(801,1111),(803,1120),(798,1129),(795,1135),(783,1145),(782,1152)])
ln('atoll','wall-shore-south',[(795,1135),(809,1140),(810,1152)])
ln('atoll','wall-coast-east',[(1231,1060),(1238,1059),(1245,1062),(1256,1056),(1268,1047),(1282,1040)])
ln('atoll','ledge-terrace',[(900,909),(900,916),(906,924),(908,935),(913,938),(923,938),(928,945),(934,946),(938,941),(939,931),(948,931),(956,927),(958,920),(957,909)])
ln('atoll','ledge-cave-north',[(953,869),(935,870),(929,865),(923,864)])
ln('atoll','ledge-cave-middle',[(698,988),(690,988),(680,986),(675,986),(671,992)])
ln('atoll','ledge-cave-west',[(613,953),(612,944),(614,935),(615,931),(608,927)])
ln('atoll','ledge-rock-wreck',[(1014,1305),(1006,1307),(1002,1313),(1004,1319),(1007,1321)])
ln('wreck','wall-wreck-1',[(1018,1325),(1026,1328),(1031,1336),(1031,1346),(1026,1354),(984,1405),(970,1413)],WB)
ln('wreck','wall-wreck-2',[(1011,1327),(961,1383),(956,1391),(955,1400)],WB)
ln('wreck','ledge-stern-west',[(977,1371),(957,1396)],WB)
ln('wreck','ledge-stern-east',[(988,1379),(994,1384),(973,1410)],WB)
t=open('drawing.svg').read()
t=re.sub(r'</svg>\s*$','',t)
names={'atoll':'Ilrusi Atoll','wreck':'Wreck','passages':'Passages'}
for k in ('passages','atoll','wreck'): t+=f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(out[k])+'\n</g>\n'
open('out/drawing.svg','w').write(t+'</svg>\n')
print(len(s.exterior.coords),[len(h.coords) for h in s.interiors],[len(v) for v in out.values()])

json.dump(ids,open('scratch/ids.json','w'),indent=0)
