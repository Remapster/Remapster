import math,re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
def arc(cx,cy,r,a0,a1,step=22.5):
    n=max(1,round(abs(a1-a0)/step))
    return [(round(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n))),round(cy+r*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(1,n)]
def cell(cy,x):   # clockwise from the north door corner x,cy-15 to the south one
    return [(x,cy-15),(x+10,cy-18),(x+14,cy-26),(x+47,cy-26),(x+67,cy-6),(x+67,cy+6),(x+47,cy+26),(x+14,cy+26),(x+10,cy+18),(x,cy+15)]
# the outline, clockwise; (id, area, points), each starts where the last ended
C=[
('wall-tf47f0','west-corridor',P('576,881 881,881 881,836 876,830 871,797 877,775 897,752 918,745 945,748 975,748 996,743 1003,730 1005,704')),
None,
('wall-t8ed4b','west-corridor',P('1043,704 1044,722 1048,746 1040,768 1018,787 995,792 973,787 945,787 925,792 919,803 915,830 911,836 911,881 1088,881 1103,876 1125,872 1133,845 1133,832')),
('wall-teb6bf','north-corridor',P('1133,832 1136,826 1137,800 1144,780 1156,764 1176,756 1200,753 1345,753 1376,745 1396,738 1420,738 1440,745 1470,753 1546,753 1560,742')),
('wall-td48c1','round-hall-north',P('1560,742')+arc(1600,704,57,136.5,467-0)+P('1583,758')),
('auto','north-corridor',P('1583,758 1570,775 1552,783 1470,783 1446,779 1430,782')),
('wall-ta50be','north-corridor',P('1430,782 1430,878')),
('wall-t2ba8a','great-hall',P('1430,878 1443,886 1454,903 1490,904 1503,889 1522,881 1602,881')),
('auto','cells',cell(896,1602)),
('auto','great-hall',P('1602,911 1523,911 1510,921 1515,934 1524,944 1527,960 1524,976 1515,986 1510,998 1523,1009 1602,1009')),
('auto','cells',cell(1024,1602)),
('auto','great-hall',P('1602,1039 1522,1039 1504,1031 1488,1010 1474,1010 1440,1036 1423,1043 1414,1064 1399,1084 1395,1106 1382,1122 1394,1137 1474,1137')),
('auto','cells',cell(1152,1474)),
('auto','great-hall',P('1474,1167 1394,1167 1374,1158 1358,1139 1338,1142 1318,1137 1305,1127 1295,1138 1295,1216')),
('wall-tf3280','south-corridor',P('1295,1216 1300,1232 1305,1258 1298,1279 1278,1297 1262,1304 1245,1303 1216,1298 1200,1295 1052,1295 1036,1288 1020,1275 1009,1252 1008,1216 1005,1203 1000,1180 990,1175 975,1171 960,1171 951,1167')),
('wall-t8fe50','round-hall-west',P('951,1167')+arc(896,1152,57,15,165,21)+P('841,1167')),
('wall-tccb0a','south-corridor',P('841,1167 818,1171 797,1177 776,1172 750,1151 744,1128 749,1103 749,1088')),
None,
('wall-t1a1ef','south-corridor',P('787,1088 787,1103 791,1121 801,1129 819,1133 841,1137')),
('wall-tfc5f7','round-hall-west',P('841,1137')+arc(896,1152,57,195,345,21)+P('951,1137')),
('wall-ta98a9','south-corridor',P('951,1137 960,1133 975,1133 1002,1128 1023,1135 1043,1160 1049,1181 1044,1203 1040,1218 1040,1246 1054,1265 1200,1265 1216,1262 1245,1257 1256,1248 1261,1230 1265,1216')),
('wall-tbff39','great-hall',P('1265,1216 1265,1138 1272,1120 1294,1102 1294,1088 1286,1080 1285,1068 1276,1064 1264,1050 1256,1039 1135,1039')),
('wall-t339ba','spiral-stairs',P('1135,1039 1122,1047 1101,1043 1087,1038 1073,1037 1074,1050 1064,1064 1050,1078 1036,1080 1012,1080 996,1075 978,1060 969,1044')),
('wall-t5e0aa','spiral-stairs',P('969,1044 969,1006 975,994 990,975 1008,968 1046,969 1070,988 1077,1002 1077,1010')),
('auto','spiral-stairs',P('1077,1010 1087,1010 1101,1005 1122,1001 1135,1009')),
('auto','great-hall',P('1135,1009 1256,1009 1264,998 1276,984 1286,978 1291,944 1302,926 1318,912 1340,906 1360,903 1372,886 1386,878')),
('wall-te5825','north-corridor',P('1386,878 1386,781')),
('wall-t80fe0','north-corridor',P('1386,781 1370,779 1345,783 1200,783 1181,787 1169,799 1168,826 1171,832')),
('wall-t3a0f3','west-corridor',P('1171,832 1171,845 1176,866 1171,888 1151,914 1136,920 1110,917 1088,911 576,911')),
]
d=lambda pts:'M'+' L'.join(f'{x},{y}' for x,y in pts)
areas={}
name={'west-corridor':'West Corridor','north-corridor':'North Corridor','round-hall-north':'Round Hall, North-east','great-hall':'Great Hall','cells':'Cells','south-corridor':'South Corridor','round-hall-west':'Round Hall, South-west','spiral-stairs':'Spiral Stairs'}
for a in ['floor']+list(name): areas[a]=[]
name={'floor':'Floor',**name}
n=1
ring=[];last=None
def add(area,id,cls,layer,dd,extra=''):
    areas[area].append(f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{dd}"{extra}/>')
def nid():
    global n; n+=1; return f'wall-{n-1}'
for c in C:
    if c is None: last=None; continue
    i,a,p=c
    assert last is None or p[0]==last,(i,p[0],last)
    last=p[-1]; ring+= [q for q in p if not ring or q!=ring[-1]]
    add(a,nid() if i=='auto' else i,'rm-s-wall','walls',d(p))
add('floor','floor-1','rm-f-floor_field','floor-L0',d(ring)+' Z')
# door jambs, 18.6 px opening
for cy,x in((896,1602),(1024,1602),(1152,1474)):
    for s in(-1,1): add('cells',nid(),'rm-s-wall','walls',d([(x,cy+15*s),(x,cy+9*s)]))
# spiral
inner=[(1040,1034)]+arc(1024,1024,19,32,360)+[(1043,1024)]
add('spiral-stairs','wall-tb78a3','rm-s-wall','walls',d(inner))
add('spiral-stairs',nid(),'rm-s-wall','walls',d([(1077,1010),(1077,1024)]))
add('spiral-stairs',nid(),'rm-s-wall','walls-hidden',d([(1031,1006),(1058,979)]))
add('spiral-stairs',nid(),'rm-s-wall','walls-hidden',d([(1077,1010),(1070,996)])) if 0 else None
L1=[(1031,1006)]+[q for q in inner if q[0]>1031 and q[1]<1024]+[(1043,1024),(1077,1024),(1077,1002),(1070,988),(1058,979)]
add('spiral-stairs','floor-2','rm-f-floor_field','floor-L1',d(L1)+' Z')
add('west-corridor','floor-3','rm-f-floor_field','context',d(P('1005,704 1005,668 1043,668 1043,704'))+' Z')
add('south-corridor','floor-4','rm-f-floor_field','context',d(P('749,1088 754,1062 750,1046 736,1036 704,1036 704,1006 740,1005 766,1016 782,1036 787,1088'))+' Z')
s=open('drawing.svg').read()
g='\n'.join(f'<g id="{a}" data-name="{name[a]}">\n'+'\n'.join(v)+'\n</g>' for a,v in areas.items())
open('out/drawing.svg','w').write(s.replace('</svg>',g+'\n</svg>'))
