from shapely.geometry import Polygon
from shapely.ops import unary_union
import re
N,B='rm-s-wall','rm-s-wall_built'
def P(s): return [tuple(int(float(v)) for v in p.split(',')) for p in s.split()]
W=[]  # area,id,class,points,layer
def w(area,id,cls,s,layer='walls'):
    p=P(s); W.append((area,id,cls,p,layer)); return p
def ring(*parts):
    r=[]
    for p in parts:
        for q in p:
            if not r or r[-1]!=q: r.append(q)
    return Polygon(r)
# ---- outer boundary, clockwise from the Konschtat exit
o1=w('entrance-tunnel','wall-t69495',N,'1030,1305 1039,1302 1045,1297 1050,1286 1050,1250 1051,1231 1050,1225 1049,1206 1042,1196 1032,1191 1005,1189 999,1185 991,1176 986,1165 986,1142 973,1126')
o2=w('west-tunnels','auto',N,'973,1126 935,1126 913,1125 895,1127 883,1133 868,1136 858,1134 852,1131 850,1057 851,1049 857,1033 859,1013 866,991 864,984 858,969 856,947 851,935 824,935 806,941 793,942 742,940 731,936 728,928 732,922 739,918 755,914')
o3=w('west-tunnels','wall-tf9bd4',N,'755,914 795,914 805,915 825,921 851,922 856,911 857,898 857,886 851,870 850,856 851,798 856,784 886,786 892,793 914,793 935,789')
o4=w('great-cavern','auto',B,'935,789 937,780 943,774 1041,774 1048,781 1051,787')
o5=w('east-tunnels','auto',N,'1051,787 1068,793 1097,794 1113,787 1126,786 1187,787 1200,792 1198,804 1198,822 1191,827 1191,833 1192,858 1189,875 1191,904 1197,921 1224,922 1242,915 1293,914 1309,918 1316,922 1320,928 1317,936 1306,940')
o6=w('east-tunnels','wall-t08f0f',N,'1306,940 1255,942 1243,941 1224,935 1198,935 1193,943 1191,952 1191,986 1189,1007 1190,1036 1184,1049 1177,1057 1167,1062 1134,1062 1131,1068')
o7=w('east-tunnels','wall-tf35a8',N,'1131,1068 1126,1080 1125,1098 1120,1114 1119,1128 1126,1144 1126,1153')
o8=w('south-tunnels','wall-t2b25a',N,'1114,1153 1113,1142 1107,1127 1055,1125 1013,1126 1007,1135 999,1139 999,1161 1006,1172 1015,1177 1036,1177 1051,1185 1060,1195 1063,1206 1062,1221 1063,1242 1061,1252 1062,1285 1061,1296 1050,1312 1044,1317 1030,1318')
outer=ring(o1,o2,o3,o4,o5,o6,o7,o8)
# ---- block A: between the north-west tunnel and the cavern
a1=w('west-tunnels','wall-t2632c',N,'955,928 951,935 934,941 927,946 923,954 920,972 911,983 902,986 878,986 872,973 870,952 863,936 863,930 870,905 871,886 878,865 877,834 878,824 884,814 891,808 935,800')
a2=w('great-cavern','wall-td521a',N,'935,800 935,822 933,843 930,850 930,865 931,880 935,888 935,908 936,925 947,928 955,928')
A=ring(a1,a2)
b1=w('south-tunnels','wall-te6d3a',N,'986,928 986,976 985,1031 983,1038 972,1050 944,1048 939,1038 932,1037 915,1040 910,1043 907,1052 908,1063 914,1070 931,1072 939,1070 949,1061 973,1062 977,1067 988,1075 986,1087 986,1100 974,1113 961,1114 895,1113 888,1110 881,1102 877,1089 878,1054 871,1036 870,1017 878,998 908,998 919,995 929,984 933,978 935,970 935,953 954,948 961,943 966,928')
b2=w('great-cavern','auto',B,'966,928 986,928')
BB=ring(b1,b2)
c1=w('south-tunnels','wall-t1c090',N,'998,928 999,951 998,967 998,1036 1006,1040 1010,1045 1012,1050 1032,1050 1045,1042 1049,1040 1069,1039 1074,1044 1077,1049 1078,1063 1073,1070 1065,1073 1054,1075 1045,1074 1039,1064 1012,1062 998,1075 998,1082 996,1101 1011,1111 1023,1115 1050,1114 1107,1114')
c2=w('east-tunnels','wall-t8aa5d',N,'1107,1114 1112,1103 1114,1090 1114,1077 1120,1065 1122,1055 1121,1048 1114,1032 1115,1014 1106,1004 1100,1000 1089,998 1069,997')
c3=w('east-tunnels','wall-t14483',N,'1069,997 1062,992 1055,984 1051,977 1049,952 1033,949 1027,946 1022,939 1018,928')
c4=w('great-cavern','auto',B,'1018,928 998,928')
C=ring(c1,c2,c3,c4)
d1=w('east-tunnels','wall-t1c117',N,'1050,799 1075,805 1096,807 1113,813 1121,814 1157,814 1166,817 1175,825 1177,832 1179,849 1178,903 1186,929 1184,937 1178,951 1178,973 1178,1027 1180,1034 1170,1044 1163,1049 1134,1050 1129,1040 1125,1027 1125,1005 1109,988 1103,986 1081,986 1073,983 1064,972 1061,955 1057,946 1050,941 1034,936 1031,931')
d2=w('great-cavern','wall-tbeebd',B,'1031,931 1040,914 1040,907')
d3=w('great-cavern','wall-t72c57',N,'1040,907 1040,899 1046,895 1046,889 1053,878 1053,857 1054,851 1051,846 1052,840 1050,824 1050,799')
D=ring(d1,d2,d3)
floor=outer.difference(unary_union([A,BB,C,D]))
# pools: the floor ends at the shore
pw=Polygon(P('742,940 731,936 728,928 732,922 739,918 743,917 748,919 751,923 752,928 751,933 748,938 743,940'))
pe=Polygon(P('1306,940 1317,936 1320,928 1316,922 1309,918 1305,917 1300,919 1297,923 1296,928 1297,933 1300,938 1305,940'))
floor=floor.difference(unary_union([pw,pe]))
# ---- inside the cavern
g='great-cavern'
edge=w(g,'wall-t549bb',B,'935,810 1050,810')
w(g,'wall-t4fdb5',N,'947,810 947,826 948,835 947,842 944,847 933,843')
w(g,'wall-tacbdb',N,'961,810 963,814 961,830 959,837 962,845 970,854 976,854 981,852 984,842 986,833 985,826 987,818 987,810')
w(g,'wall-t0637b',N,'1023,810 1021,814 1022,828 1025,837 1022,845 1014,854 1008,854 1003,852 1000,842 998,833 999,826 997,818 997,810')
w(g,'wall-t95098',N,'1038,810 1037,826 1036,835 1040,843 1051,846')
# side platforms
wp=w(g,'wall-t3e79e',B,'930,854 938,855 945,863 945,870 938,877 931,880')
ep=w(g,'wall-tb20a1',B,'1053,857 1048,857 1041,861 1037,866 1038,873 1041,880 1052,880')
br=w(g,'wall-t2df01',B,'949,864 1031,864 1031,870 949,870 949,864')
# terraces and flights
w(g,'wall-tc4654',B,'947,928 947,904 982,904')
w(g,'auto',N,'947,904 935,908')
w(g,'wall-t279bc',B,'970,904 970,886 991,886')
w(g,'wall-tedd6d',B,'979,879 991,879 997,876 1003,877 1007,884 1008,893')
w(g,'wall-t7ec35',B,'977,893 1012,893 1013,907 1002,907')
w(g,'auto',B,'1013,907 1040,907')
w(g,'wall-t6477c',B,'1000,900 982,900 982,928')
w(g,'wall-ta589b',B,'989,907 1002,907 1002,928')
w(g,'auto',B,'982,912 1002,912','walls-hidden'); w(g,'auto',B,'982,922 1002,922','walls-hidden')
for x in (954,992,1030):
    for s in (-6,6): w('north-doors','auto',B,f'{x+s},810 {x+s},778','walls-hidden')
deck=Polygon(P('935,810 935,789 937,780 943,774 1041,774 1048,781 1051,787 1050,799 1050,810'))
south=Polygon(P('947,928 947,904 970,904 970,886 979,886 979,879 991,879 997,876 1003,877 1007,884 1008,893 1012,893 1013,907 1040,907 1040,914 1031,931 1018,928'))
epf=Polygon(ep+[(1053,878)])
built=unary_union([south.intersection(floor),epf.intersection(floor)])
nat=floor.difference(built).difference(deck)
# ---- write
def d(g):
    out=''
    for p in (getattr(g,'geoms',None) or [g]):
        if p.area<3: continue
        p=p.simplify(0); 
        for i,r in enumerate([p.exterior,*p.interiors]):
            c=list(r.coords)[:-1]
            if r.is_ccw!=(i>0): c=c[::-1]
            out+='M'+' L'.join(f'{round(x)},{round(y)}' for x,y in c)+' Z '
    return out.strip()
F=[]
def f(area,layer,cls,geo,extra=''):
    F.append((area,f'<path id="floor-{len(F)+1}" class="{cls}" data-layer="{layer}"{extra} d="{d(geo)}"/>'))
f('west-tunnels','floor-L0','rm-f-floor_field',nat)
for gg in (getattr(built,'geoms',None) or [built]): f(g,'floor-L0','rm-f-floor_built',gg)
f(g,'floor-L1','rm-f-floor_built',Polygon(wp+[(930,865)]))
f(g,'floor-L1','rm-f-floor_built',Polygon(br)); f(g,'floor-L1','rm-f-floor_built',deck)
f(g,'floor-L1','rm-f-floor_built',Polygon(P('982,900 989,900 989,907 1002,907 1002,928 982,928')))
f('entrance-tunnel','context','rm-f-floor_field',Polygon(P('1030,1305 998,1305 998,1318 1030,1318')),' data-covered="no"')
f('east-tunnels','context','rm-f-floor_field',Polygon(P('1114,1153 1114,1185 1126,1185 1126,1153')),' data-covered="no"')
for x in (954,992,1030): f('north-doors','context','rm-f-floor_field',Polygon([(x-6,810),(x-6,778),(x+6,778),(x+6,810)]),' data-covered="yes"')
areas=[('great-cavern','Great Cavern'),('west-tunnels','West Tunnels'),('south-tunnels','South Tunnels'),('east-tunnels','East Tunnels'),('entrance-tunnel','Entrance Tunnel'),('north-doors','North Doors')]
n=0; body=''
for a,name in areas:
    body+=f'<g id="{a}" data-name="{name}">\n'
    body+=''.join(x+'\n' for ar,x in F if ar==a)
    for ar,id,cls,p,lay in W:
        if ar!=a: continue
        if id=='auto': n+=1; id=f'wall-{n}'
        c=' Z' if p[0]==p[-1] else ''
        q=p[:-1] if c else p
        body+=f'<path id="{id}" class="{cls}" data-layer="{lay}" d="M'+' L'.join(f'{x},{y}' for x,y in q)+c+'"/>\n'
    body+='</g>\n'
s=open('drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n</svg>\n'  # canvas and styles only
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print(outer.is_valid,[x.is_valid for x in (A,BB,C,D)],nat.geom_type,built.geom_type)
