import re
from shapely.geometry import Polygon,LineString,MultiPolygon,box
from shapely.ops import unary_union
def P(s): return [tuple(map(int,q.split(','))) for q in s.split()]
def rev(p): return p[::-1]
areas={k:[] for k in ['north-caves','gate-way','ring-hall','breakaway-bridge','altar','north-hall','south-hall','west-walkway','fishing-cave']}
names={'north-caves':'North Caves','gate-way':'Gate Way','ring-hall':'Ring Hall','breakaway-bridge':'Breakaway Bridge','altar':'Altar of the Dawn','north-hall':'North Hall','south-hall':'South Hall','west-walkway':'West Walkway','fishing-cave':'Fishing Cave'}
n=[0];fn=[0]
def d(p,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if close else '')
def wall(a,p,id=None,built=False,layer='walls',close=False,extra=''):
    if isinstance(p,str): p=P(p)
    if not id: n[0]+=1; id=f'wall-{n[0]}'
    areas[a].append(f'<path id="{id}" class="rm-s-wall{"_built" if built else ""}" data-layer="{layer}"{extra} d="{d(p,close)}"/>')
    return p
def floor(a,g,layer='floor-L0',cls='rm-f-floor_field',extra=''):
    polys=g.geoms if hasattr(g,'geoms') else [g]
    for q in polys:
        if q.geom_type!='Polygon' or q.area<6: continue
        fn[0]+=1
        s=' '.join(d([(round(x),round(y)) for x,y in list(r.coords)[:-1]],True) for r in [q.exterior,*q.interiors])
        areas[a].insert(0,f'<path id="floor-{fn[0]}" class="{cls}" fill-rule="evenodd" data-layer="{layer}"{extra} d="{s}"/>')
# ---- north caves; L0 floor ends at x 896 / 1165 / 1195 / 917, context goes on
NWt=wall('north-caves','896,621 922,620 933,623 940,626 957,643 970,647 1010,647 1018,648 1036,654 1050,667 1064,666 1075,667 1092,659 1113,636 1130,632 1165,633',id='wall-tf89b1')
E1=wall('north-caves','1165,660 1140,660 1131,662 1118,670 1105,686 1105,698 1097,723 1100,728 1100,740 1120,746 1137,760 1154,776 1161,780 1170,781 1195,780')
SE=wall('north-caves','1195,806 1171,807 1149,803 1135,795 1105,766 1092,769 1079,782 1080,791 1086,798 1098,796 1104,806 1104,819 1099,830 1076,830 1056,837')
W1=wall('north-caves','896,649 911,648 924,652 931,658 941,670 949,690 960,695 978,697 995,695 1007,690 1016,679 1028,682 1035,698 1026,706 1004,711 997,716 997,726 1000,737 992,743 980,744 957,766 945,780 934,783 917,781')
SW=wall('north-caves','917,805 934,806 950,804 964,795 996,767 1009,772 1024,784 1024,793 1027,805 1020,818 1026,828 1042,837')
# gate way
GW=wall('gate-way','1042,837 1037,849 1035,857 1035,869 1038,879 1049,888 1068,891 1073,903 1073,921 1065,927 1062,934 1062,953 1075,960 1066,966 1060,978 1060,988 1073,999 1073,1055')
GE=wall('gate-way','1056,837 1063,850 1065,862 1069,868 1077,874 1089,876 1099,888 1103,901 1103,916 1115,928 1115,943 1112,954 1101,960 1110,967 1115,974 1115,989 1103,1000 1103,1056',id='wall-t2fcd5')
# ring outer
RN=wall('ring-hall','1024,1068 1038,1069 1073,1055')
RE=wall('ring-hall','1119,1257 1121,1248 1150,1226 1162,1216 1173,1203 1174,1193 1192,1184 1198,1158 1198,1134 1190,1118 1188,1107 1176,1089 1161,1086 1135,1067 1103,1056',id='wall-t08daf')
RS=wall('ring-hall','1021,1236 1036,1236 1044,1238 1058,1249 1061,1257')
AL=wall('altar','1061,1257 1074,1257 1074,1273 1103,1273 1103,1257 1119,1257',built=True)
# corridors to the west
CN=wall('north-hall','846,978 865,995 880,998 894,996 937,997 956,1002 1012,1058 1024,1068',id='wall-tbac63')
CS=wall('south-hall','844,1328 846,1319 857,1313 865,1306 936,1307 952,1304 964,1296 1021,1236',id='wall-t9191f')
# closed ring: corridor north, ring west, corridor south, ramp edges, walkway
IN_=wall('ring-hall','861,1029 866,1026 934,1025 944,1028 953,1035 995,1077 1004,1086 1004,1100 996,1122 993,1143 998,1187 1006,1205 1003,1221 959,1263 944,1276 934,1279 862,1278 856,1259 853,1244 838,1223 827,1218 794,1215 787,1202 786,1163 786,1141 786,1107 789,1096 797,1090 829,1086 838,1081 853,1061 856,1045',id='wall-t9ced1',close=True)
# north hall
wNe=wall('north-hall','795,973 796,954 793,936 794,921 800,913 808,909 843,908 850,911 857,921 859,934 859,944')
wNs=wall('north-hall','859,951 859,955 849,963 846,978')
wUa=wall('north-hall','766,959 778,960 784,972 795,973')
wUb=wall('north-hall','714,1014 714,999 718,976 722,966 730,962 742,960 758,959',id='wall-tcd74f')
wUc=wall('north-hall','762,1089 761,1112 762,1141'.replace('762,1089','769,1089').replace('769,1089','714,1022 714,1031 719,1042 725,1047 733,1050 767,1053 770,1069 769,1089 763,1101'),id='wall-t50561')
WW=wall('west-walkway','762,1141 762,1163 763,1203 770,1225 767,1251')
# south hall
sA=wall('south-hall','767,1251 738,1255 727,1258 719,1265 715,1276 714,1282',id='wall-t8de9a')
sB=wall('south-hall','714,1290 715,1309 718,1328 722,1339 732,1344 758,1345')
sC=wall('south-hall','766,1345 776,1341 784,1331 795,1330',id='wall-t2807a')
sD=wall('south-hall','795,1330 795,1351 794,1379 800,1391 812,1396 845,1396 855,1388 859,1380 859,1361',id='wall-ta8deb')
sE=wall('south-hall','859,1354 858,1343 848,1340 844,1328')
# pits: rim, ending where the slope meets the floor
pitN='795,973 799,992 796,1011 795,1024 795,1051 797,1057 813,1060 824,1056 826,1039 820,1024 819,1000 819,966'
wall('north-hall',pitN,id='wall-tc92ff')
pitS='795,1330 799,1312 796,1293 795,1280 797,1263 796,1249 811,1245 819,1247 826,1259 826,1268 819,1290 819,1342'
wall('south-hall',pitS,id='wall-t9702f')
cornN=wall('north-hall','795,1034 803,1047 819,1058')
cornS=wall('south-hall','797,1268 803,1258 818,1247')
# lower passages: seen east of the ramps, hidden under them
pNe=wall('fishing-cave','854,1057 861,1069 864,1080 867,1109 873,1115',id='wall-te7d2e')
pNw=wall('fishing-cave','838,1081 842,1088 838,1113 831,1115 812,1111 795,1115 791,1122 787,1141',id='wall-t2613d')
pSe=wall('fishing-cave','873,1190 864,1193 866,1212 864,1227 861,1236 854,1247',id='wall-t4f9fd')
pSw=wall('fishing-cave','787,1163 789,1175 793,1188 805,1191 831,1189 839,1191 840,1216 838,1223',id='wall-t2d0aa')
h=dict(layer='walls-hidden')
hNe=wall('fishing-cave','822,1030 847,1051 854,1057',**h); hNw=wall('fishing-cave','819,1058 838,1081',**h)
hSe=wall('fishing-cave','854,1247 825,1273',**h); hSw=wall('fishing-cave','838,1223 818,1247',**h)
# basin and channel
wall('fishing-cave','873,1115 885,1118 895,1139 910,1142 934,1142',id='wall-t69a02')
wall('fishing-cave','873,1190 886,1186 895,1165 910,1162 934,1162')
bankNE=wall('fishing-cave','859,1141 869,1138 873,1115')
bankSE=wall('fishing-cave','859,1163 868,1166 873,1190',id='wall-t33eef')
wall('fishing-cave','787,1141 800,1141'); wall('fishing-cave','787,1163 800,1163')
wall('fishing-cave','813,1141 845,1141',id='wall-t60458'); wall('fishing-cave','813,1163 845,1163')
for x in (800,813,845,859): wall('fishing-cave',[(x,1141),(x,1163)],built=True)
# west tunnel, runs under the walkway
wall('west-walkway','745,1141 762,1141',id='wall-tb3fb0'); wall('west-walkway','745,1163 762,1163')
wall('west-walkway','762,1141 786,1141',**h); wall('west-walkway','762,1163 786,1163',**h)
# shaft and bridge
hw=P('1079,1104 1070,1086 1058,1085 1051,1089 1041,1102 1030,1118 1023,1136 1018,1152 1018,1166 1024,1180 1041,1200')
hw2=P('1053,1212 1066,1218 1072,1217 1079,1200')
wall('ring-hall',hw,id='wall-t76238'); wall('ring-hall',hw2,id='wall-t53b4e')
he1=P('1097,1104 1106,1086 1124,1086 1135,1100 1145,1115 1157,1130 1161,1143 1161,1158 1156,1178 1150,1190 1137,1200')
he2=P('1125,1209 1108,1218 1104,1217 1097,1200')
he=he1+he2
wall('ring-hall',he1,id='wall-t812a6'); wall('ring-hall',he2,id='wall-40')
wall('breakaway-bridge','1079,1104 1079,1200',built=True); wall('breakaway-bridge','1097,1104 1097,1200',built=True)
# pillars
import math
def pil(a,s,id=None): return Polygon(wall(a,s,id=id,close=True))
pl=[pil('north-caves','965,684 969,681 975,684 976,690 970,693 965,690'),
 pil('north-caves','1050,703 1053,696 1060,694 1066,699 1066,706 1060,711 1053,710'),
 pil('north-caves','1019,758 1024,754 1031,757 1032,765 1026,769 1020,766',id='wall-t13295'),
 pil('north-caves','1042,773 1045,766 1052,763 1059,767 1060,775 1055,781 1047,781'),
 pil('north-caves','1067,764 1071,759 1078,761 1078,767 1072,771',id='wall-t21840'),
 pil('north-hall','814,954 818,947 823,947 829,954 830,963 819,966',id='wall-t891f0'),
 pil('north-hall','755,1014 758,1008 767,1007 773,1014 767,1021 758,1020',id='wall-te6208'),
 pil('north-hall','784,1035 794,1035 793,1043 787,1044',id='wall-t12eda'),
 pil('south-hall','755,1268 759,1264 765,1267 766,1275 760,1277 756,1274'),
 pil('south-hall','784,1267 786,1261 793,1260 794,1267'),
 pil('south-hall','807,1360 812,1356 818,1360 817,1367 810,1367',id='wall-t6abc8')]
# ---- floors
cut=unary_union(pl)
PN=Polygon(P(pitN)); PS=Polygon(P(pitS))
caves=Polygon(NWt+E1+SE+rev(SW)+rev(W1)).buffer(0)
floor('north-caves',caves-cut)
floor('gate-way',Polygon(GW+rev(GE)))
inner=Polygon(IN_)
shaftW=Polygon(hw+hw2); shaftE=Polygon(he)
ring=Polygon(RN+[(1103,1056)]+rev(RE)+[(1061,1257)]+rev(RS))-inner-shaftW-shaftE-box(1079,1104,1097,1200)
floor('breakaway-bridge',box(1079,1104,1097,1200),cls='rm-f-floor_built')
floor('altar',Polygon(P('1074,1257 1074,1273 1103,1273 1103,1257')),cls='rm-f-floor_built')
west=Polygon(wNe+wNs+CN+[(1021,1236)]+rev(CS)+rev(sE)+rev(sD)+rev(sC)+rev(sB)+rev(sA)+rev(WW)+rev(wUc)+wUb+wUa).buffer(0)
ringout=Polygon(RN+[(1103,1056)]+rev(RE)+[(1061,1257)]+rev(RS))
west=unary_union([(west-inner-ringout-cut),ring]).buffer(.6,join_style=2).buffer(-.6,join_style=2)
L1n=Polygon(hNe+rev(hNw)+P('824,1056 826,1039')) if 0 else Polygon(P('822,1030 847,1051 853,1061 838,1081 819,1058 824,1056 826,1039'))
L1s=Polygon(P('825,1273 853,1246 853,1244 838,1223 818,1247 819,1247 826,1259 826,1268'))
L1w=box(762,1141,786,1163)
rockN=Polygon(P('795,1034 803,1047 819,1058 813,1060 797,1057 795,1051')); rockS=Polygon(P('797,1268 803,1258 818,1247 811,1245 796,1249 797,1263'))
up=west-PN-PS-L1n-L1s-L1w
for q in up.geoms if hasattr(up,'geoms') else [up]:
    if q.area>6: 
        c=q.representative_point(); floor('west-walkway' if 1100<c.y<1200 and c.x<790 else 'ring-hall',q)
floor('north-hall',PN-rockN-cut); floor('south-hall',PS-rockS-cut)
low_n=Polygon(P('822,1030')+hNe[1:]+pNe[1:]+rev(bankNE)[1:]+[(787,1141)]+rev(pNw)[1:]+rev(hNw)[1:]+P('824,1056 826,1039'))
low_s=Polygon(rev(hSe)[0:1]+P('826,1268 826,1259 818,1247')+rev(hSw)[1:]+rev(pSw)[1:]+bankSE+pSe[1:])
floor('fishing-cave',low_n.buffer(0)); floor('fishing-cave',low_s.buffer(0))
for x0,x1 in((800,813),(845,859)): floor('fishing-cave',box(x0,1141,x1,1163),cls='rm-f-floor_built')
floor('west-walkway',box(745,1141,787,1163))
for a,g in(('north-hall',L1n),('south-hall',L1s),('west-walkway',L1w)): floor(a,g,'floor-L1')
# context
for a,s in(('north-caves','896,621 877,621 864,624 862,645 875,648 896,649'),('north-caves','1165,633 1180,634 1199,637 1199,658 1179,661 1165,660'),
 ('north-caves','1195,780 1207,779 1229,781 1229,805 1195,806'),('north-caves','917,781 903,780 884,781 884,803 917,805'),
 ('west-walkway','745,1141 718,1141 718,1163 745,1163'),
 ('ring-hall','1041,1200 1024,1180 1018,1166 1018,1152 1023,1136 1030,1118 1041,1102 1051,1089 1066,1105 1050,1122 1042,1140 1041,1158 1050,1174 1057,1188 1060,1203 1053,1212')):
    floor(a,Polygon(P(s)),'context',extra=' data-covered="no"' if a=='ring-hall' else '')
# door stubs
for a,id,s in(('north-hall','_0q3','758,959 755,959 755,934 768,934 768,959 766,959'),('north-hall','_0q4','714,1014 714,1011 690,1011 690,1024 714,1024 714,1022'),
 ('north-hall','_0q2','859,944 859,941 884,941 884,954 859,954 859,951'),('south-hall','_0q5','714,1282 714,1280 690,1280 690,1293 714,1293 714,1290'),
 ('south-hall','_0q6','758,1345 755,1345 755,1370 768,1370 768,1345 766,1345'),('south-hall','_0q7','859,1354 859,1350 884,1350 884,1363 859,1363 859,1361')):
    fn[0]+=1; areas[a].append(f'<path id="floor-{fn[0]}" class="rm-s-room" data-layer="interiors" data-sub-area="{id}" d="{d(P(s))}"/>')
floor('ring-hall',Polygon(P('1125,1209 1137,1200 1150,1190 1156,1178 1161,1158 1161,1155 1136,1155 1131,1168 1123,1182 1121,1196')),'context',extra=' data-covered="no"')
t=open('scratch/template.svg').read()
body=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in areas.items())
open('out/drawing.svg','w').write(t.replace('</svg>',body+'</svg>'))
