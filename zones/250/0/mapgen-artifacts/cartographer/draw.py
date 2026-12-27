import re
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union
W={}  # name -> points; natural or built
def P(s): return [tuple(int(v) for v in p.split(',')) for p in s.split()]
G=[]  # (area,name,[xml])
def area(i,n): G.append((i,n,[]))
def put(x): G[-1][2].append(x)
def d(pts,close=False): return 'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if close else '')
n=[0]
def line(pts,cls='wall',id=None,layer='walls',extra=''):
    if isinstance(pts,str): pts=P(pts)
    close=pts[0]==pts[-1] and len(pts)>2
    if close: pts=pts[:-1]
    if id is None: n[0]+=1; id='wall-%d'%n[0]
    put('<path id="%s" data-layer="%s" class="rm-s-%s"%s d="%s"/>'%(id,layer,cls,extra,d(pts,close)))
def poly(g):
    out=[]
    gs=list(g.geoms) if hasattr(g,'geoms') else [g]
    for p in gs:
        if p.area<30: continue
        for r in [p.exterior]+list(p.interiors):
            q=[]
            for a,b in list(r.coords)[:-1]:
                t=(round(a),round(b))
                if not q or q[-1]!=t: q.append(t)
            out.append(d(q,True))
    return ' '.join(out)
f=[0]
def floor(g,cls,layer='floor-L0',extra=''):
    f[0]+=1
    put('<path id="floor-%d" data-layer="%s" class="rm-f-%s" fill-rule="evenodd"%s d="%s"/>'%(f[0],layer,cls,extra,poly(g)))
rev=lambda s:P(s)[::-1]
def S(*a):
    r=[]
    for s in a:
        for p in (P(s) if isinstance(s,str) else s):
            if not r or r[-1]!=p: r.append(p)
    return r

# --- coast and rocks
area('coast','Pamtam Straits coast')
line('576,702 598,707 617,714 639,716 653,715 678,719 690,719 712,717 727,720 749,732 763,738 782,747 806,766 815,780 818,793 805,839 800,870 803,904 807,921 819,934 832,936 844,939 861,929',id='wall-t94e97')
line('971,832 991,819 1005,810 1022,805 1029,796 1039,791 1051,780 1059,767 1075,766 1101,769 1121,769 1128,766 1139,755 1147,737 1153,730 1164,721 1189,712 1202,711 1215,701 1229,679 1237,666 1252,662 1267,653 1280,650 1293,640 1300,627 1322,620 1344,627',id='wall-t880c7')
for i,c in (('wall-tea1b1','754,701 758,696 766,695 770,700 768,708 761,711 755,708 754,701'),
          ('wall-te2a45','755,725 760,720 766,722 767,729 761,733 756,731 755,725'),
          ('wall-t777f1','1117,731 1125,726 1133,726 1137,732 1136,739 1130,744 1122,743 1117,738 1117,731'),
          ('wall-t5d1d2','1101,750 1105,745 1112,745 1116,750 1112,756 1105,756 1101,750')):
    line(c,id=i)

# --- auction
area('auction','Auction clearing')
Rn='677,975 672,973 664,960 660,947 660,934 666,909 666,896 662,883 653,871 627,866 602,869 576,866 560,870 552,881 551,896 551,922 557,947 557,960 550,986 550,998 553,1011 567,1022'
Rs='585,1024 590,1018 614,1022 627,1022 640,1019 653,1019 666,1011 672,998 677,993'
ring=Polygon(S(Rn,Rs))
plat=Polygon(P('563,877 640,877 640,966 653,966 653,975 677,975 677,993 653,993 653,1004 585,1004 585,1024 567,1024 567,1004 563,1004'))
floor(ring.difference(plat),'floor_field'); floor(plat,'floor_built')
line(Rn,id='wall-td5d3d'); line(Rs,id='wall-te023b')
line('677,993 653,993 653,1004 585,1004 585,1024',cls='wall_built')
line('567,1022 567,1004 563,1004 563,877 640,877 640,966 653,966 653,975 677,975',cls='wall_built',id='wall-t7e4cd')
line('567,1022 576,1024 585,1024',id='wall-23')
u=' data-unreached="1"'
ct='567,1022 564,1032 557,1039 549,1034 541,1024 525,1020 523,1038 535,1044 546,1052 575,1056 584,1049 585,1024'
floor(Polygon(P(ct)),'paper'); line(ct,cls='trail',id='wall-t01036',extra=u)

# --- tunnels
def tunnel(i,name,a,b,ia,ib):
    area(i,name); floor(Polygon(S(a,rev(b))),'paper')
    line(a,'trail',ia); line(b,'trail',ib)
tunnel('tunnel-west','Tunnel to the auction','677,975 702,972 714,973 730,976 742,989 742,1001 740,1014 756,1021 766,1031 767,1050 762,1063 763,1072',
 '677,993 700,995 716,998 719,1007 713,1024 717,1036 741,1042 744,1050 746,1073','wall-ted1d1',None)
tunnel('tunnel-middle','Tunnel to the middle clearing','870,1075 883,1078 909,1080 918,1088 918,1098 926,1105','862,1101 875,1098 894,1100 899,1123 926,1122',None,None)
tunnel('tunnel-quay','Tunnel from the quay','996,888 1008,881 1015,860 1026,850 1042,838 1050,835 1075,836 1082,845 1087,883 1084,901','996,905 1011,906 1024,896 1034,883 1037,869 1049,858 1062,858 1066,870 1064,883 1067,901',None,'wall-t22f13')
tunnel('tunnel-east','Tunnel to the east clearing','1143,1067 1138,1086 1132,1098 1124,1109 1120,1138 1127,1147 1141,1147 1159,1148','1161,1067 1157,1091 1151,1105 1138,1119 1146,1126 1159,1130',None,'wall-tb768a')
tunnel('tunnel-south','Tunnel to the south clearing','1003,1237 997,1251 991,1264 989,1290 998,1309 1002,1316 1018,1314','1021,1236 1023,1253 1021,1264 1011,1268 1005,1280 1007,1290 1018,1297','wall-teab1f','wall-t6949c')
tunnel('tunnel-southeast','Tunnel from the east to the south clearing','1181,1238 1180,1248 1165,1245 1152,1243 1143,1245 1141,1266 1143,1273','1199,1239 1200,1267 1188,1269 1170,1265 1161,1273',None,None)

# --- village clearing and gate
area('village-gate','Village Gate')
vW='746,1073 742,1092 741,1129 742,1145 754,1153 758,1162 768,1165 771,1174 781,1178 785,1191'
vN='763,1072 768,1078 781,1074 793,1062 796,1050 795,1025 799,1016 807,1014 818,1017 845,1011'
vE='880,1022 885,1037 880,1046 871,1052 867,1062 870,1075'
vS='862,1101 855,1112 854,1124 847,1128 837,1148 832,1154 829,1174 819,1178 815,1191'
low='845,1011 848,1021 861,1022'
floor(Polygon(S(vN,low,vE,vS,rev(vW))),'floor_field')
line(vW,id='wall-t60ce5'); line(vN,id='wall-t47df2'); line(vE,id='wall-t509ab'); line(vS,id='wall-t13d65')
line('805,1153 832,1153',cls='wall_built',id='wall-t9acb8')
line('754,1153 783,1153',cls='wall_built',id='wall-24')
ex='785,1191 782,1203 784,1213 794,1217 797,1229 797,1242 794,1254 784,1258 781,1267 771,1270 768,1280 759,1284 756,1293 759,1331 759,1344 777,1344 777,1306 781,1293 790,1290 794,1280 803,1277 807,1268 819,1268 828,1263 831,1254 829,1245 820,1239 818,1229 818,1216 815,1203 815,1191'
floor(Polygon(P(ex)),'floor_field','context',' data-covered="no"')

# --- quay
area('quay','Air Travel Agency quay')
q=Polygon(P('861,819 880,819 880,832 938,832 938,781 956,781 956,832 971,832 971,888 996,888 996,905 971,905 971,934 933,934 907,960 880,960 880,1022 861,1022'))
wg='844,939 851,973 850,986 845,998 845,1011'
er='991,819 985,832 982,846 982,870 996,888'
sr='996,905 986,922 979,942 971,944 960,945 946,940 932,947 929,958 920,966 895,973 880,990'
floor(Polygon(S('861,929 844,939',wg,low)),'floor_field')
floor(Polygon(S('971,832',er,'996,888 971,888')),'floor_field')
floor(Polygon(S('996,905',sr,'880,960 907,960 933,934 971,934 971,905')),'floor_field')
floor(q,'floor_built')
line(wg); line(low); line(er,id='wall-t68326'); line(sr,id='wall-t08ee5')
line('996,905 971,905 971,934 933,934 907,960 880,960 880,1022',cls='wall_built',id='wall-t35b13')
line('861,1022 861,819 880,819 880,832 938,832 938,781 956,781 956,832 971,832 971,888 996,888',cls='wall_built',id='wall-t28d19')
line('880,832 880,921',cls='wall_built')

# --- north-east
area('northeast-platform','North-east platform')
nW='1067,901 1050,911 1042,922 1040,934 1043,947 1043,960 1035,986 1035,998 1046,1024 1046,1037 1040,1050 1037,1062 1024,1072 1013,1083'
nE='1088,1075 1101,1062 1114,1060 1126,1066 1143,1067'
nR='1161,1067 1178,1059 1187,1050 1190,1037 1190,1024 1187,1011 1187,986 1193,973 1193,960 1187,947 1184,934 1187,922 1178,909 1165,909 1139,914 1114,912 1084,901'
led='1013,1083 1024,1080 1037,1073 1054,1068'; led2='1054,1068 1071,1068'; led3='1071,1068 1088,1075'
floor(Polygon(S(nW,led,led2,led3,nE,nR)),'floor_field')
np=Polygon(P('1067,901 1084,901 1084,922 1178,922 1178,1049 1161,1049 1161,1067 1143,1067 1143,1049 1071,1049 1071,1089 1054,1089 1054,1049 1050,1049 1050,922 1067,922'))
floor(np,'floor_built','floor-L1')
line(nW,id='wall-ta9e74'); line(nE); line(nR)
line(led,id='wall-tb7007'); line(led2,layer='walls-hidden'); line(led3)
line('1084,901 1084,922 1178,922 1178,1049 1161,1049 1161,1067',cls='wall_built',id='wall-t67e52')
line('1143,1067 1143,1049 1071,1049 1071,1089',cls='wall_built',id='wall-t528dd')
line('1054,1089 1054,1049 1050,1049 1050,922 1067,922 1067,901',cls='wall_built',id='wall-t8e452')

# --- middle
area('middle-platform','Middle platform')
mN='926,1105 933,1101 938,1088 947,1079 960,1082 976,1081 986,1078 998,1083 1013,1083'
mW='926,1122 931,1126 938,1139 939,1152 934,1165 933,1178 938,1190 939,1203 938,1216 947,1225 958,1223 973,1223 986,1226 1003,1237'
mE='1021,1236 1037,1226 1045,1224 1072,1224 1085,1216 1087,1203 1087,1190 1084,1178 1084,1152 1088,1139 1088,1126 1082,1101 1082,1088 1088,1075'
mp=Polygon(P('947,1089 1075,1089 1075,1215 1021,1215 1021,1236 1003,1237 1003,1215 947,1215 947,1122 926,1122 926,1105 947,1105'))
floor(Polygon(S(mN,led,led2,led3,rev(mE),rev(mW))).difference(mp),'floor_field'); floor(mp,'floor_built')
line(mN,id='wall-t698b6'); line(mW,id='wall-t652d2'); line(mE,id='wall-t54f37')
line('926,1105 947,1105 947,1089 1054,1089',cls='wall_built',id='wall-t6073c')
line('1071,1089 1075,1089 1075,1215 1021,1215 1021,1236',cls='wall_built',id='wall-t7875a')
line('1003,1237 1003,1215 947,1215 947,1122 926,1122',cls='wall_built',id='wall-t759f0')

# --- east
area('east-platform','East platform')
eN='1159,1130 1165,1116 1178,1114 1190,1114 1216,1120 1229,1120 1254,1114 1280,1114 1293,1117 1304,1123 1313,1138 1315,1150 1313,1165 1316,1180 1316,1195 1311,1212 1306,1220 1293,1227 1280,1229 1267,1229 1242,1223 1229,1223 1216,1227 1199,1239'
eW='1159,1148 1154,1178 1154,1190 1157,1203 1157,1216 1165,1229 1181,1238'
ep=Polygon(P('1159,1130 1178,1130 1178,1127 1216,1127 1216,1139 1305,1139 1305,1215 1199,1215 1199,1239 1181,1238 1181,1215 1178,1215 1178,1148 1159,1148'))
floor(Polygon(S(eN,rev(eW))).difference(ep),'floor_field'); floor(ep,'floor_built')
line(eN,id='wall-t09eb5'); line(eW)
line('1159,1130 1178,1130 1178,1127 1216,1127 1216,1139 1305,1139 1305,1215 1199,1215 1199,1239',cls='wall_built')
line('1181,1238 1181,1215 1178,1215 1178,1148 1159,1148',cls='wall_built')
line('1178,1152 1197,1152',cls='wall_built'); line('1210,1152 1216,1152 1216,1139',cls='wall_built')

# --- south
area('south-platform','South platform')
sN='1018,1297 1026,1285 1037,1283 1062,1285 1075,1283 1088,1280 1101,1280 1114,1283 1126,1281 1143,1273'
sE='1161,1273 1172,1280 1174,1306 1178,1318 1178,1331 1174,1344 1174,1382 1178,1395 1178,1408 1174,1420 1164,1430 1139,1428 1114,1433 1101,1430 1088,1434 1062,1427 1037,1430 1027,1421 1024,1408 1026,1395 1024,1382 1030,1357 1030,1344 1027,1331 1018,1314'
sp=Polygon(P('1018,1297 1037,1297 1037,1293 1143,1293 1143,1273 1161,1273 1161,1293 1165,1293 1165,1420 1037,1420 1037,1314 1018,1314'))
floor(Polygon(S(sN,sE)).difference(sp),'floor_field'); floor(sp,'floor_built')
line(sN,id='wall-t50ad6'); line(sE,id='wall-t14869')
line('1018,1297 1037,1297 1037,1293 1143,1293 1143,1273',cls='wall_built')
line('1161,1273 1161,1293 1165,1293 1165,1420 1037,1420 1037,1314 1018,1314',cls='wall_built')

s=open('drawing.svg').read(); head=s[:s.index('</defs>')+7]
body='\n'.join('<g id="%s" data-name="%s">\n%s\n</g>'%(a,b,'\n'.join(x)) for a,b,x in G)
open('out/drawing.svg','w').write(head+'\n'+body+'\n</svg>\n')
