from geo import *
from fl import build
from shapely.geometry import LineString as LS
from shapely import affinity
G=lambda g:shapely.set_precision(g,1)
def pts(s): return [tuple(map(float,p.split(','))) for p in s.split()]
P=build()
P=Polygon(P.exterior,[h for h in P.interiors if not any(box(*b).contains(Polygon(h)) for b in
  [(1040,905,1056,925),(1035,1070,1066,1112),(965,978,1004,1012),(948,1034,970,1080),(894,1100,930,1138),(882,1048,905,1092),(840,1016,874,1058),(756,908,794,954)])])
P=P.union(Polygon(pts('1106,816 1133,813 1130,820 1130,836 1108,836')))
P=P.union(Polygon(pts('571,892 583,896 591,889 593,908 574,908')))
P=P.difference(box(500,934,533,954)).union(box(514,938,537,949))
P=max(P.geoms,key=lambda p:p.area) if P.geom_type=='MultiPolygon' else P
P=G(P.simplify(1.2))
# crevices
west=P.intersection(box(500,800,737,1120))
fill=west.buffer(11,join_style='mitre').buffer(-11,join_style='mitre').difference(P)
CB=[(544,872,574,942),(544,946,574,1016),(589,860,608,944),(589,974,606,1034),(614,916,628,972),(620,880,636,918),(620,970,640,1060),(653,884,671,949),(646,948,660,1004),(653,1003,668,1040),(654,838,669,882),(684,864,704,913),(684,944,704,1008),(684,1038,702,1080)]
pits=[]
for b in CB:
    g=G(fill.intersection(box(*b)).buffer(-1,join_style='mitre').buffer(1,join_style='mitre'))
    for p in getattr(g,'geoms',[g]):
        if p.area>60: pits.append(p)
pits=[G(p.union(Polygon(pts('655,849 663,846 668,862 668,872 658,872')))) if box(650,840,672,882).contains(p) else p for p in pits]
def tip(p,b,t): return G(p.union(Polygon(pts(t)))) if box(*b).contains(p) else p
for b,t in [((614,916,628,972),'617,911 621,921 617,923'),((614,905,628,972),'617,977 617,966 621,968'),((646,948,660,1004),'649,943 653,953 649,955'),((646,940,660,1004),'649,1009 649,998 653,1000')]: pits=[tip(p,b,t) for p in pits]
Z={'north':(1110,640,1160,718),'northeast':(1302,700,1345,800),'east':(1310,930,1340,990),'south':(1120,1240,1150,1275),'southwest':(830,1303,890,1370),'ledge':(752,835,800,856),'loop':(925,1205,960,1233),'northeast-rock':(1245,818,1290,845)}
ZU=shapely.union_all([box(*b) for b in Z.values()])
main=G(P.difference(ZU).difference(shapely.union_all(pits)))
parts=sorted(getattr(main,'geoms',[main]),key=lambda p:-p.area)
main=[p for p in parts if p.area>40]
tun={}
for n,b in Z.items():
    g=G(P.intersection(box(*b))); g=max(getattr(g,'geoms',[g]),key=lambda p:p.area); tun[n]=g
MB=shapely.union_all([r for p in main for r in [LS(p.exterior.coords)]+[LS(h.coords) for h in p.interiors]])
TB=shapely.union_all([LS(g.exterior.coords) for g in tun.values()])
PB=shapely.union_all([LS(p.exterior.coords) for p in pits])
def lm(g): 
    g=shapely.line_merge(g); return [q for q in getattr(g,'geoms',[g]) if q.geom_type=='LineString' and q.length>0]
castle=box(513,937.5,531.5,950.5)
gate=shapely.union_all([box(1409.9,1180,1420,1220),box(513,938,514.4,950)])
walls=MB.difference(TB.buffer(.02)).difference(PB.buffer(.02)).difference(gate)
cs=[q for q in lm(walls.intersection(box(513,938.5,533.5,949.5)))]
print('main',[(round(p.area),p.bounds) for p in main]); print('pits',[(p.bounds,round(p.area)) for p in pits]); print({n:(round(t.area),t.bounds) for n,t in tun.items()})
def d(q,close=False):
    c=[(round(x),round(y)) for x,y in q.coords]
    o=[c[0]]
    for a in c[1:]:
        if a!=o[-1]: o.append(a)
    if len(o)>3 and o[0]==o[-1]: return 'M'+' L'.join(f'{x},{y}' for x,y in o[:-1])+' Z'
    return 'M'+' L'.join(f'{x},{y}' for x,y in o)
def pd(p): return ' '.join(d(r) for r in [p.exterior,*p.interiors])
groups={k:[] for k in ['snowfield','upper-fields','west-terraces','castle-gate','south-ways','east-ways','camp','tunnels','outer-cliffs']}
names={'snowfield':'Snowfield','upper-fields':'Upper Fields','west-terraces':'West Terraces','castle-gate':'Castle Gate','south-ways':'South Ways','east-ways':'East and North Ways','camp':'Camp','tunnels':'Covered Ways','outer-cliffs':'Outer Cliffs'}
n={'w':0,'f':0}
def add(g,kind,dd,cls,layer,extra='',id=None):
    if not id: n[kind]+=1; id={'w':'wall','f':'floor'}[kind]+'-%d'%n[kind]
    groups[g].append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{dd}"/>')
strip=box(514,938,531,949)
for p in main:
    p=G(p.difference(strip)); add('snowfield','f',pd(p),'rm-f-floor_field','floor-L0',' fill-rule="evenodd"')
add('castle-gate','f','M514,938 L531,938 L531,949 L514,949 Z','rm-f-floor_built','floor-L0')
add('castle-gate','f','M466,938 L514,938 L514,949 L466,949 Z','rm-f-floor_built','context',' data-covered="yes"')
ex=[c for c in main[0].exterior.coords if c[0]>=1410]; ex=sorted(ex,key=lambda c:c[1]); print('exit pts',ex)
x0=int(ex[0][0]);y0,y1=int(ex[0][1]),int(ex[-1][1])
add('east-ways','f',f'M{x0},{y0} L1422,1198 L1432,1194 L1446,1196 L1446,1208 L1432,1203 L1422,1206 L{x0},{y1} Z','rm-f-floor_field','context')
for k_,g in tun.items(): add('tunnels','f',pd(g),'rm-f-paper','floor-L0')
for q in lm(TB.difference(MB.buffer(.02))): add('tunnels','w',d(q),'rm-s-trail','walls')
builtbox=box(513,937.5,531.2,949.5)
for q in lm(walls.intersection(builtbox)): add('castle-gate','w',d(q),'rm-s-wall_built','walls')
W2=[]
for q in lm(walls.difference(builtbox)):
    c=q.centroid; x,y=c.x,c.y
    if q.length<3: print('short',q.wkt[:90]); continue
    # long lines are cut where the areas meet
    W2.append(q)
cut=[box(400,600,744,1400),box(744,600,1140,856),box(1140,600,1500,1400),box(744,856,1140,1160),box(744,1160,1140,1400)]
ar=['west-terraces','upper-fields','east-ways','snowfield','south-ways']
for q in W2:
    b=[q.intersection(z).length for z in cut]; i=int(np.argmax(b)); add(ar[i],'w',d(q),'rm-s-wall','walls')
for p in pits: add('west-terraces','w',d(p.exterior),'rm-s-wall','walls',' data-pit="1"')
def snapto(s):
    return 'M'+' L'.join(s.split())
led={'tdf342':('west-terraces','733,1033 733,1005 726,993 733,981 729,966 725,942 729,913 726,887'),
'tc1':None}
bd=shapely.union_all([LS(p.exterior.coords) for p in main]+[LS(h.coords) for p in main for h in p.interiors])
def ledge(id,g,s,ends=(1,1)):
    c=pts(s)
    for e,i in zip(ends,(0,-1)):
        if e:
            vs=[v for l in bd.geoms for v in l.coords] if hasattr(bd,'geoms') else list(bd.coords)
            v=min(vs,key=lambda v:(v[0]-c[i][0])**2+(v[1]-c[i][1])**2); print(id,c[i],'->',v); c[i]=v
    add(g,'w',d(LS(c)),'rm-s-wall','walls',id=id)
ledge('ledge-tdf342','west-terraces',led['tdf342'][1],(1,0))
ledge('ledge-t1962c','upper-fields','746,873 753,878 747,896 749,905 753,910 748,927 754,938 762,947 770,950 780,946 788,937 790,924 796,918 812,912 820,916 840,919 863,915 868,917 873,901 876,880 879,874 875,859',(1,0))
ledge('ledge-t12214','upper-fields','773,856 758,856 760,862 765,872 762,881 763,895 761,907',(1,0))
ledge('ledge-teee97','upper-fields','885,857 889,874 887,888 885,907 893,917 903,920',(0,1))
ledge('ledge-t3b151','upper-fields','982,951 1002,947 1012,930 1015,917 1031,915 1036,905 1032,897 1036,887 1031,877 1034,859',(1,0))
ledge('ledge-t24542','upper-fields','1044,857 1041,875 1044,880 1049,909 1053,917 1058,916 1075,905 1076,892 1071,882 1075,876 1078,857 1091,851 1107,841 1112,830',(0,0))
def rect(cx,cy,L,w,a):
    r=affinity.rotate(box(cx-L/2,cy-w/2,cx+L/2,cy+w/2),a,origin=(cx,cy)); return d(G(r).exterior)
B=lambda dd:add('camp','w',dd,'rm-s-wall_built','walls')
for r in [(858,1038,31,14,113),(894,1069,34,15,90),(959,1056,36,13,88),(988,996,31,14,38),(912,1119,32,16,42),(1050,1091,32,14,116),(774,931,25,11,127),(1060,834,11,11,30),(1182,959,12,12,0)]: B(rect(*r))
B('M1112,822 L1130,822 L1130,834 L1125,837 L1117,837 L1112,834 Z')
CL='''1001,707 1012,722 1022,727 1040,724 1046,728 1066,724 1078,728 1090,727 1107,716 1111,706 1118,695 1124,691
1146,689 1154,695 1160,701 1164,713 1174,725 1189,727 1200,724 1206,728 1218,727 1226,723 1237,714 1239,701 1257,692 1269,682 1271,674
1033,671 1040,684 1055,694 1070,686 1078,674 1072,656 1062,649
1168,846 1180,842 1192,845 1200,848 1207,830 1225,820 1236,810 1239,795 1236,784 1240,778 1239,765 1257,755 1268,747 1271,733 1277,728 1283,727 1289,734 1293,745 1301,756 1310,759
1322,794 1320,822 1321,835 1315,841 1303,845 1291,854 1289,869 1292,878 1288,886 1291,906 1302,915 1310,919 1321,916 1332,907 1335,898
1337,941 1346,937 1356,942 1363,951 1367,958
1271,990 1260,974 1250,969 1240,971 1237,985 1237,1004 1222,1010 1210,1018 1206,1032 1211,1044 1218,1047 1238,1048 1251,1047 1260,1065 1268,1074 1283,1079 1288,1085 1293,1098 1300,1107 1310,1111 1327,1108 1346,1111 1362,1100 1367,1090
809,802 822,821 842,817 858,815 875,812 895,807 906,807 920,812 940,808 951,798 947,791 939,781 930,777
734,809 724,814 714,828 716,837 728,843 742,839 749,829
711,1048 713,1058 724,1075 738,1079 754,1068 760,1056
809,1154 813,1163 830,1175 848,1172 862,1175 872,1170 876,1158
990,1271 973,1258 969,1250 968,1238 972,1226 969,1221 971,1207 982,1197 1000,1192 1014,1196 1026,1193 1036,1198 1047,1214 1053,1225 1066,1227 1075,1238 1079,1246 1076,1257 1067,1267 1058,1271
1097,1278 1102,1268 1118,1257 1124,1261
1147,1264 1154,1257 1161,1251 1166,1236 1187,1224 1193,1214 1198,1204 1207,1196 1218,1193 1228,1197 1239,1214 1236,1232 1239,1246 1235,1259 1218,1271
1289,1278 1294,1268 1303,1260 1317,1255 1325,1236 1342,1225 1356,1229 1367,1246
809,1310 813,1303 820,1293 834,1289 850,1300 855,1310
877,1345 888,1336 898,1321 905,1315 908,1303 916,1294 926,1289 937,1292 946,1300 951,1310
600,1093 618,1096 638,1097 648,1101 658,1111 663,1122 659,1129 642,1144'''
for s in CL.split('\n'): add('outer-cliffs','w','M'+' L'.join(s.split()),'rm-s-wall','walls',' data-unreached="1"')
ring=lambda cx,cy,rx,ry,k:'M'+' L'.join(f'{cx+rx*np.cos(t):.0f},{cy+ry*np.sin(t):.0f}' for t in np.linspace(0,2*np.pi,k,endpoint=False))+' Z'
for r in [(1024,768,23,23,14),(1024,768,11,11,10),(1154,917,11,20,12)]: add('outer-cliffs','w',ring(*r),'rm-s-wall','walls',' data-unreached="1"')
src=open('drawing.svg').read().replace('</svg>','')
body=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in groups.items())
open('out/drawing.svg','w').write(src+body+'</svg>\n')
s=open('out/drawing.svg').read()
import re
extra=''
for i in ('t03a73','t589aa'):
    dd=re.search(r'id="wall-%s".*? d="([^"]*)"'%i,open('walls.svg').read()).group(1)
    extra+=f'<path id="ledge-{i}" class="rm-s-wall" data-layer="walls" d="{dd}"/>\n'
s=s.replace('data-name="Snowfield">\n','data-name="Snowfield">\n'+extra)
open('out/drawing.svg','w').write(s)
