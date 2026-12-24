import re
src=open('out/drawing.svg').read()
head=src[:src.index('</defs>')+7]
W='rm-s-wall_built'; F='rm-f-floor_built'
G={}
order=[('outer-ring','Outer ring and arc'),('platforms','Platforms'),('hall-ring','Ring of the hall'),('palace','Grand Duke Palace'),('hall','Audience hall'),('auction-house','Upper Auction House'),('quadrangle','Quadrangle'),('lower-court','Lower court'),('lifts','Lifts'),('south-gate','South gate')]
order+=[('room-%d'%r,'Room %d'%r) for r in (431,432,433,434,435,436)]
order+=[('passage-west','Back passage between rooms 433 and 434'),('passage-east','Back passage between rooms 435 and 436'),('passage-south','Back passage between rooms 431 and 432')]
for k,_ in order: G[k]=[]
def P(s):
    return 'M'+' L'.join(s.split())
def add(a,layer,id,cls,d,extra=''):
    if d[0]!='M': d=P(d)
    G[a].append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')
def wall(a,id,d,x=''): add(a,'walls',id,W,d,x)
def hid(a,id,d): add(a,'walls-hidden',id,W,d)
U=' data-unreached="1"'
n=[0]
def w():
    n[0]+=1; return f'wall-{n[0]}'
f=[0]
def fl():
    f[0]+=1; return f'floor-{f[0]}'
def mir(s): return ' '.join(f'{2048-int(p.split(",")[0])},{p.split(",")[1]}' for p in s.split())
# scenery
G['outer-ring']+= [f'<circle id="{w()}" class="{W}" data-layer="walls"{U} cx="1024" cy="1024" r="{r}"/>' for r in (547,493)]
import math
def arc(R,a0,a1,p0,p1):
    n=6; st=math.radians((a1-a0)/n); k=4/3*math.tan(st/4)*R; d='M'+p0
    c=math.cos; q=math.sin; r=lambda x,y:f'{round(1024+x)},{round(1024+y)}'
    for i in range(n):
        t=math.radians(a0)+st*i; u=t+st
        d+=' C'+r(R*c(t)-k*q(t),R*q(t)+k*c(t))+' '+r(R*c(u)+k*q(u),R*q(u)-k*c(u))+' '+(p1 if i==n-1 else r(R*c(u),R*q(u)))
    return d
def smooth(s,a,b):
    """corners up to point a and from b on, one curve through the points between"""
    P_=[tuple(map(int,x.split(','))) for x in s.split()]; d='M'+' L'.join(f'{x},{y}' for x,y in P_[:a+1])
    T=lambda i:(P_[min(i+1,b)][0]-P_[max(i-1,a)][0],P_[min(i+1,b)][1]-P_[max(i-1,a)][1])
    for i in range(a,b):
        (x0,y0),(x1,y1)=P_[i],P_[i+1]; t0,t1=T(i),T(i+1); L=math.hypot(x1-x0,y1-y0)/3
        n0,n1=math.hypot(*t0),math.hypot(*t1)
        d+=f' C{round(x0+t0[0]/n0*L)},{round(y0+t0[1]/n0*L)} {round(x1-t1[0]/n1*L)},{round(y1-t1[1]/n1*L)} {x1},{y1}'
    return d+''.join(f' L{x},{y}' for x,y in P_[b+1:])
wall('outer-ring',w(),arc(385,-81.2,84.9,'1083,644','1058,1407'),U)
wall('outer-ring','wall-t28f67',arc(346,-80.2,84.4,'1083,683','1058,1368'),U)
exec(open('scratch/platforms.py').read())
# ring round the hall
outer='1002,730 989,730 978,714 966,714 946,723 911,747 895,761 879,783 870,802 865,832 870,862 879,881 895,903 911,917 946,941 966,950 978,950 989,934 1005,934'
rim='984,722 978,720 966,720 948,728 914,752 899,766 885,787 875,805 871,832 875,859 885,877 899,898 914,912 948,936 966,944 978,944 984,942'
inner='1002,749 986,749 978,738 966,738 952,743 938,751 924,762 905,781 891,788 883,803 877,832 883,861 889,874 902,874 911,889 924,902 938,913 952,921 966,926 978,926 986,915 998,915 1008,924'
exec(open('scratch/ring.py').read())
# one floor of level 0
hull='858,1021 998,1021 1008,1011 1008,909 973,909 973,832 902,832 902,845 902,800 944,800 944,804 973,804 973,781 1008,781 1008,685 965,685 965,615 1083,615 1083,685 1040,685 1040,781 1075,781 1075,804 1104,804 1104,790 1146,790 1146,842 1104,842 1104,832 1075,832 1075,909 1040,909 1040,1011 1050,1021 1142,1021 1142,1034 1155,1034 1155,1050 1200,1050 1200,1229 1206,1229 1206,1269 1155,1269 1155,1229 1162,1229 1162,1206 1142,1206 1142,1283 1104,1283 1104,1309 1040,1309 1040,1338 1046,1344 1046,1356 1037,1356 1032,1362 1032,1375 1016,1375 1016,1362 1011,1356 1002,1356 1002,1344 1008,1338 1008,1296 995,1296 995,1280 907,1280 907,1245 874,1245 874,1139 907,1139 907,1104 858,1104 858,1141 797,1141 797,1116 765,1116 765,1107 752,1107 752,1090 774,1090 774,1009 752,1009 752,991 765,991 765,982 858,982'
hull=hull.replace('973,832 902,832 902,845 902,800 944,800 944,804','973,832 944,832 944,845 902,845 902,800 944,800 944,804')
NW='973,1066 1012,1066 1012,1117 986,1125 986,1172 973,1172 962,1165 950,1158 950,1088 973,1088'
NE='1037,1066 1101,1066 1101,1121 1092,1123 1082,1123 1075,1130 1059,1130 1059,1126 1037,1118'
E_='1062,1150 1074,1150 1082,1156 1101,1156 1101,1171 1062,1171'
SW='950,1210 962,1203 973,1197 986,1197 986,1200 1027,1200 1027,1216 1020,1222 1020,1238 950,1238'
SE='1046,1200 1075,1200 1075,1206 1101,1206 1101,1238 1053,1238 1053,1222 1046,1216'
pitW='998,826 1011,826 1011,870 998,870'; pitE='1037,826 1050,826 1050,870 1037,870'
add('quadrangle','floor-L0',fl(),F,' '.join(P(s)+' Z' for s in (hull,NW,NE,E_,SW,SE,pitW,pitE)),' fill-rule="evenodd"')
add('palace','floor-L0',fl(),F,P('949,552 1099,552 1099,615 949,615')+' Z')
# upper floors
opening='986,826 1062,826 1062,845 1056,851 1056,864 1062,870 1062,896 1037,896 1030,890 1018,890 1011,896 986,896 986,870 992,864 992,851 986,845'
add('hall','floor-L1',fl(),F,P('1002,707 1046,707 1046,806 1075,806 1075,909 1030,909 1030,922 1043,922 1043,941 1005,941 1005,922 1018,922 1018,909 973,909 973,806 1002,806')+' Z '+P(opening)+' Z',' fill-rule="evenodd"')
add('quadrangle','floor-L1',fl(),F,P('1101,1178 1142,1178 1142,1206 1101,1206')+' Z')
for s in ('946,1158 950,1158 962,1165 962,1203 950,1210 946,1210','1106,1121 1101,1121 1092,1123 1090,1139 1092,1156 1106,1156','1020,1230 1053,1230 1053,1244 1020,1244'):
    add('quadrangle','floor-L1',fl(),F,P(s)+' Z')
# palace court
wall('palace','wall-t5933a','965,615 1083,615')
wall('palace','wall-tdff2c','965,615 965,685 1008,685')
wall('palace','wall-te61ef','1083,615 1083,685 1040,685')
wall('palace','wall-t9d3ed','1008,685 1008,707')
wall('palace','wall-t2c50b','1040,685 1040,707')
# hall
hid('hall','wall-tbfdbd','1008,707 1008,781 1002,781'); hid('hall','wall-tb9f79','1040,707 1040,781 1046,781')
wall('hall','wall-t8b76d','1018,798 1002,798')
wall('hall','wall-t5ede4','1030,798 1046,798')
wall('hall','wall-te3e02','1002,707 1046,707'); wall('hall',w(),'1002,707 1002,806'); wall('hall',w(),'1046,707 1046,806')
wall('hall','wall-t3dd5f','1002,781 973,781 973,804'); wall('hall',w(),'973,804 973,832'); wall('hall',w(),'973,832 973,909 1018,909 1018,922')
wall('hall','wall-tc4aa4','1046,781 1075,781 1075,804'); wall('hall',w(),'1075,804 1075,832'); wall('hall',w(),'1075,832 1075,909 1030,909 1030,922')
wall('hall','wall-t4b9cd','973,806 1002,806')
wall('hall','wall-t3147d','1046,806 1075,806')
wall('hall','wall-t5be8d','973,804 947,804 947,832 973,832')
wall('hall','wall-t8bd69','1075,804 1101,804 1101,832 1075,832')
wall('hall','wall-td5bfe','1011,826 986,826 986,845 992,851 992,864 986,870 986,896 1011,896 1018,890 1030,890 1037,896 1062,896 1062,870 1056,864 1056,851 1062,845 1062,826 1037,826')
wall('hall','wall-tab76d',P(pitW)+' Z'); wall('hall','wall-te738f',P(pitE)+' Z')
wall('hall','wall-t45236','1008,909 1008,922'); wall('hall',w(),'1040,909 1040,922')
wall('hall','wall-t2c99e','M1018,922 L1005,922 L1005,941 L1043,941 L1043,922 L1030,922')
hid('hall',w(),'1008,922 1008,941'); hid('hall',w(),'1040,922 1040,941')
# corridor and quadrangle
wall('quadrangle','wall-t291d2','1008,941 1008,1011 998,1021 858,1021')
wall('quadrangle','wall-tb03a0','1040,941 1040,1011 1050,1021 1142,1021 1142,1034 1155,1034 1155,1050 1200,1050')
wall('auction-house','wall-tdf4c2','858,1021 858,982 765,982 765,991 752,991 752,1009 774,1009 774,1090 752,1090 752,1107 765,1107 765,1116 797,1116 797,1141 858,1141 858,1104 907,1104')
wall('auction-house','wall-t234f1','855,1066 907,1066')
wall('auction-house','wall-t6ae7c','886,1085 821,1085 821,1122 797,1122')
wall('quadrangle','wall-t13683','907,1066 907,1139 874,1139')
wall('quadrangle','wall-tbef10','874,1139 874,1245 907,1245 907,1280')
wall('quadrangle','wall-t49ca1','874,1245 874,1280 907,1280')
wall('quadrangle','wall-te651e','907,1280 995,1280 995,1296 1008,1296 1008,1338')
wall('quadrangle','wall-td8cb5','950,1158 950,1088 973,1088 973,1066 1012,1066 1012,1117 986,1125 986,1172 973,1172 962,1165')
wall('quadrangle','wall-t2fd3c','1101,1121 1101,1066 1037,1066 1037,1118 1059,1126 1059,1130 1075,1130 1082,1123 1092,1123')
wall('lower-court','wall-tdad63',P(E_)+' Z')
wall('quadrangle','wall-td8250','950,1158 962,1165 962,1203 950,1210 950,1238 1020,1238')
wall('lower-court','wall-t100de','962,1203 973,1197 986,1197 986,1200 1027,1200 1027,1216 1020,1222 1020,1238')
wall('lower-court','wall-tb3fdd','1101,1206 1075,1206 1075,1200 1046,1200 1046,1216 1053,1222 1053,1238')
wall('quadrangle','wall-t9334a','1020,1230 1053,1230')
wall('quadrangle','wall-td7e3b','1101,1121 1092,1123 1090,1139 1092,1156')
wall('quadrangle','wall-td693a','1101,1171 1101,1238 1053,1238')
wall('quadrangle','wall-t5c52a','1142,1178 1142,1283 1104,1283 1104,1309 1040,1309 1040,1338')
wall('quadrangle','wall-tb0e7e','1165,1098 1165,1178 1142,1178')
hid('lower-court','wall-tbe609','1101,1178 1142,1178'); hid('lower-court','wall-t5dd03','1101,1206 1142,1206')
hid('lower-court','wall-t9e786','962,1165 946,1179'); hid('lower-court','wall-t10e87','962,1203 946,1189')
hid('lower-court','wall-teaed4','1092,1123 1106,1134'); hid('lower-court','wall-t9551b','1092,1156 1106,1144')
hid('lower-court','wall-tfd42d','1020,1230 1032,1244'); hid('lower-court','wall-tb12b5','1053,1230 1042,1244')
# lifts
wall('lifts','wall-t2fac1','1200,1050 1200,1229 1206,1229 1206,1269 1195,1269')
wall('lifts','wall-t2ec3b','1142,1206 1162,1206 1162,1229 1155,1229 1155,1269 1168,1269')
add('lifts','context',fl(),F,P('1168,1269 1195,1269 1195,1280 1168,1280')+' Z')
# gate
wall('south-gate','wall-t20f1b','1008,1338 1002,1344 1002,1356 1011,1356 1016,1362 1016,1375')
wall('south-gate',w(),'1040,1338 1046,1344 1046,1356 1037,1356 1032,1362 1032,1375')
wall('south-gate',w(),'1002,1344 990,1344 990,1426 1058,1426 1058,1344 1046,1344')
add('south-gate','context',fl(),F,P('1016,1375 1032,1375 1032,1407 1016,1407')+' Z')
# rooms
R={'431':'M1032,1244 L1027,1251 L1011,1251 L1011,1296 L1024,1296 L1024,1287 L1069,1287 L1069,1281 M1069,1273 L1069,1251 L1047,1251 L1042,1244',
'432':'M1085,1268 L1085,1290 L1104,1290 M1120,1283 L1120,1246 L1085,1246 L1085,1260',
'433':'M946,1179 L938,1174 L938,1158 L892,1158 L892,1172 L902,1172 L902,1216 L908,1216 M916,1216 L938,1216 L938,1194 L946,1189',
'434':'M920,1232 L899,1232 L899,1245 M907,1267 L943,1267 L943,1232 L928,1232',
'435':'M1136,1107 L1114,1107 L1114,1129 L1106,1134 M1106,1144 L1114,1149 L1114,1165 L1158,1165 L1158,1152 L1150,1152 L1150,1107 L1144,1107',
'436':'M1131,1091 L1152,1091 L1152,1056 L1109,1056 L1109,1091 L1123,1091'}
import sys
RC=open('scratch/roomclass').read().strip()
for r,d in R.items(): add('room-'+r,'walls-hidden',w(),RC,d,f' data-sub-area="{r}"')
# the sides only: the other two are the rooms' own
for a,d in (('west','M902,1216 L902,1232 M934,1232 L934,1216'),('east','M1117,1091 L1117,1107 M1149,1107 L1149,1091'),('south','M1069,1255 L1085,1255 M1085,1287 L1069,1287')):
    add('passage-'+a,'walls-hidden',w(),RC,d)
add('room-432','interiors','floor-21',RC,'M1104,1290 L1120,1290 L1120,1283',' data-sub-area="432"')
add('room-434','interiors','floor-22',RC,'M899,1245 L899,1267 L907,1267',' data-sub-area="434"')
out=head+'\n'+'\n'.join(f'<g id="{k}" data-name="{nm}">\n'+'\n'.join(G[k])+'\n</g>' for k,nm in order)+'\n</svg>\n'
open('out/drawing.svg','w').write(out)
