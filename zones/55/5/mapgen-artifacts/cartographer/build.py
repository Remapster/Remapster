import re
from shapely.geometry import Polygon, LineString, MultiLineString, Point
from shapely.ops import unary_union, linemerge
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def poly(s): 
    p=Polygon(P(s)); assert p.is_valid,s[:40]; return p
south=poly("842,1171 839,1177 845,1179 846,1186 857,1196 873,1198 878,1210 883,1209 890,1202 892,1195 900,1196 903,1204 911,1212 919,1213 925,1211 934,1214 941,1214 948,1209 950,1199 959,1195 963,1195 969,1209 975,1213 1002,1213 1011,1220 1016,1221 1026,1219 1035,1212 1037,1207 1046,1210 1054,1206 1060,1213 1065,1213 1071,1218 1073,1235 1077,1240 1083,1242 1099,1238 1108,1218 1129,1216 1131,1211 1149,1195 1158,1196 1167,1207 1173,1210 1187,1206 1204,1208 1210,1199 1206,1187 1210,1173 1212,1148 1208,1136 1198,1129 1196,1114 1187,1107 1190,1100 1188,1089 1181,1080 1175,1078 1165,1079 1159,1081 1157,1087 1160,1091 1155,1096 1154,1101 1151,1106 1146,1108 1136,1097 1129,1094 1109,1111 1099,1110 1096,1112 1093,1118 1077,1122 1063,1108 1047,1106 1042,1094 1037,1094 1030,1101 1027,1109 1022,1110 1016,1105 1013,1097 1003,1092 1004,1084 1011,1081 1013,1076 1020,1073 1021,1065 1019,1059 1023,1053 1021,1045 1007,1034 1003,1021 1016,1009 1017,1000 1012,995 1010,990 999,980 983,978 978,966 973,967 962,982 956,981 943,968 936,966 933,973 926,974 916,985 914,1001 902,1006 902,1011 909,1018 917,1021 915,1030 905,1033 902,1044 897,1046 890,1044 879,1032 871,1030 869,1037 862,1038 852,1049 850,1065 838,1070 839,1075 853,1086 851,1091 841,1092 834,1104 835,1107 846,1115 837,1126 837,1133 848,1139 853,1155 844,1162")
north=poly("968,912 977,918 981,928 980,934 986,939 1012,942 1027,939 1047,957 1061,955 1071,952 1081,962 1085,962 1094,961 1107,954 1109,957 1109,964 1096,976 1094,982 1097,994 1105,996 1114,1004 1128,1006 1134,1018 1139,1017 1150,1002 1157,1004 1168,1016 1175,1018 1179,1010 1186,1010 1196,999 1198,983 1210,977 1210,973 1203,966 1195,962 1195,957 1207,952 1213,946 1214,928 1213,918 1195,900 1196,891 1208,880 1210,872 1204,864 1200,859 1191,852 1175,850 1170,838 1165,838 1158,845 1155,853 1150,853 1143,839 1136,835 1126,834 1119,827 1112,824 1104,823 1098,827 1089,842 1094,850 1091,853 1085,853 1084,847 1079,843 1051,834 1046,835 1032,847 1028,853 1021,853 1008,841 1002,838 991,836 981,842 970,841 966,848 970,861 966,875 964,897")
nei=poly("1225,860 1222,865 1222,871 1225,886 1233,888 1251,874 1268,876 1273,868 1271,858 1282,847 1285,839 1279,832 1262,835 1258,838 1242,833 1224,834 1219,842")
swi=poly("910,1220 904,1220 899,1225 900,1235 909,1245 900,1255 899,1265 910,1277 915,1277 924,1270 932,1260 937,1260 945,1266 952,1263 957,1252 955,1245 957,1239 957,1223 945,1221 925,1221")
nwi=poly("971,807 979,816 987,817 995,825 1005,822 1015,809 1014,800 1009,795 1008,788 1001,778 996,777 979,784 971,802")
mid=poly("1034,996 1035,1001 1044,1008 1050,1009 1056,1014 1065,1015 1077,1005 1079,1000 1078,993 1073,987 1072,981 1065,971 1060,969 1043,976 1040,987 1035,992")
ship=poly("1168,1048 1237,1016 1243,1014 1252,1015 1258,1020 1260,1030 1257,1038 1250,1045 1182,1076 1172,1074 1164,1066 1163,1057")
def bar(c,w=4):
    b=LineString(P(c)).buffer(w,cap_style=2,join_style=2)
    return Polygon([(round(x),round(y)) for x,y in b.exterior.coords])
BR={'west':bar("822,1165 838,1167 850,1164"),'midw':bar("1012,1003 1024,998 1041,997"),'mide':bar("1072,997 1085,996 1099,988"),
 'nw':bar("998,818 993,828 992,843"),'ne':bar("1202,874 1212,868 1227,867"),'sw':bar("939,1207 938,1218 941,1231"),
 'plank':bar("1171,1083 1179,1067"),'north':bar("1112,829 1128,821"),'nei':bar("1273,846 1294,832"),'nwi':bar("980,801 958,800")}
CTX={'west':bar("788,1163 822,1165"),'north':bar("1128,821 1160,805"),'nei':bar("1294,832 1321,814"),'nwi':bar("958,800 924,798")}
S1=poly("1002,1213 1005,1206 1011,1199 1020,1196 1029,1199 1035,1207 1035,1212 1026,1219 1016,1221 1011,1220")
S2=poly("1071,1218 1078,1216 1088,1214 1098,1216 1107,1220 1099,1238 1083,1242 1077,1240 1073,1235")
S3=poly("1071,952 1074,945 1082,939 1092,938 1100,942 1105,955 1094,961 1085,962 1081,962")
S4=poly("1093,1118 1096,1112 1099,1110 1109,1111 1111,1120 1108,1128 1101,1131 1095,1127")
inlet=poly("1071,1175 1082,1170 1075,1156 1089,1151 1097,1168 1105,1174 1109,1184 1107,1188 1101,1189 1096,1184 1092,1183 1083,1190 1070,1187")
S5=poly("1083,1190 1087,1200 1093,1204 1099,1203 1106,1197 1106,1188 1101,1189 1096,1184 1092,1183")
rocks={'nm1':"1004,896 1008,890 1015,886 1029,883 1036,887 1043,887 1043,905 1030,909 1014,911 1007,908",
'nm2':"1055,886 1058,883 1072,878 1082,883 1094,884 1102,889 1113,889 1126,884 1134,877 1146,883 1159,883 1164,888 1165,894 1164,903 1159,909 1159,919 1164,928 1164,935 1171,943 1165,954 1165,967 1159,973 1147,974 1140,969 1138,955 1144,950 1137,946 1133,928 1124,922 1116,917 1110,921 1104,917 1101,921 1099,925 1092,927 1089,930 1083,929 1079,925 1078,919 1073,914 1069,913 1055,909",
'wm1':"947,1030 946,1018 951,1012 965,1010 972,1016 971,1036 968,1040 966,1049 943,1050 941,1041",
'wm2':"883,1092 882,1082 888,1075 914,1073 922,1070 936,1071 947,1069 954,1064 968,1063 977,1068 979,1071 973,1082 974,1093 968,1098 976,1102 979,1120 983,1124 995,1131 1004,1133 1017,1139 1031,1139 1037,1145 1039,1164 1035,1167 1034,1172 1031,1179 1027,1184 1019,1188 1011,1187 1008,1182 1007,1176 1004,1173 1003,1162 992,1164 985,1164 977,1171 966,1165 948,1163 941,1159 937,1160 934,1156 937,1142 944,1138 953,1127 952,1117 948,1113 945,1104 935,1100 928,1094 923,1095 920,1101 917,1101 911,1095 908,1101 903,1104 902,1113 891,1113 887,1103 879,1100 878,1097",
'cisl':"883,1141 888,1137 891,1126 902,1127 911,1137 923,1146 921,1159 916,1170 908,1170 902,1165 891,1166 885,1162 883,1159",
'crock':"915,1113 928,1115 927,1121 921,1127 914,1125",
'se':"1115,1159 1114,1147 1120,1140 1132,1139 1140,1145 1147,1140 1160,1137 1170,1141 1173,1146 1175,1155 1168,1162 1158,1164 1142,1168 1118,1165",
'sp1':"985,799 991,803 995,800 992,791 987,789 984,794",'sp2':"1051,991 1057,993 1060,988 1056,982 1051,981 1048,986"}
R={k:poly(v) for k,v in rocks.items()}
TN=poly("1043,887 1055,886 1055,909 1043,905"); TW=poly("943,1050 966,1049 968,1063 954,1064 947,1069")
trails=["1043,887 1043,905","1055,886 1055,909","943,1050 966,1049","947,1069 954,1064 968,1063"]
tr=unary_union([LineString(P(t)) for t in trails]).buffer(.4,cap_style=2)
Rk=lambda *k: unary_union([R[i] for i in k])
G={'north-island':'North island','middle-islet':'Middle islet','south-island':'South island','north-west-islet':'North-west islet','north-east-islet':'North-east islet','south-west-islet':'South-west islet','ship':'Ship'}
out={g:[] for g in G}; n=[0]
def d(cs,close):
    q=[]
    for x,y in cs:
        t=(round(x),round(y))
        if not q or q[-1]!=t:q.append(t)
    if close and q[0]==q[-1]:q.pop()
    return "M"+" L".join(f"{x},{y}" for x,y in q)+(" Z" if close else "") if len(q)>1 else ""
def add(g,layer,cls,dd,pre,extra=""):
    if not dd:return
    n[0]+=1; fr=' fill-rule="evenodd"' if dd.count('M')>1 and layer.startswith('floor') else ''
    out[g].append(f'<path id="{pre}-{n[0]}" class="{cls}" data-layer="{layer}" d="{dd}"{fr}{extra}/>')
def lines(g,geom,cls='rm-s-wall',layer='walls'):
    if geom.is_empty:return
    if geom.geom_type!='LineString': 
        geom=linemerge([x for x in geom.geoms if x.geom_type=='LineString'])
    for l in ([geom] if geom.geom_type=='LineString' else geom.geoms):
        if l.length<2.5: continue
        add(g,layer,cls,d(l.coords,l.is_ring),'ledge' if cls=='L' else 'wall')
def floor(g,geom,cls,layer='floor-L0',extra=""):
    for p in ([geom] if geom.geom_type=='Polygon' else geom.geoms):
        if p.area<4: continue
        add(g,layer,cls,' '.join(d(r.coords,True) for r in [p.exterior,*p.interiors]),'floor',extra)
allbr=unary_union(list(BR.values())+list(CTX.values()))
brctx=allbr.buffer(.01)
lands={'south-island':(south,[inlet,S1,S2,S4,S5]+[R[k] for k in('wm1','wm2','cisl','crock','se')],TW),
'north-island':(north,[S3,R['nm1'],R['nm2']],TN),'north-west-islet':(nwi,[R['sp1']],None),'north-east-islet':(nei,[],None),
'south-west-islet':(swi,[],None),'middle-islet':(mid,[R['sp2']],None)}
for g,(land,holes,tun) in lands.items():
    f=land.difference(unary_union(holes+([tun] if tun else [])) if holes or tun else Polygon())
    floor(g,f,'rm-f-floor_field')
    if tun: floor(g,tun,'rm-f-paper')
    # walls: coast + rock outlines, with the bridge mouths open
    lines(g,land.exterior.difference(brctx))
    done=land.exterior.buffer(.4)
    for h in holes:
        b=h.exterior.difference(done).difference(tr) 
        lines(g,b); done=done.union(h.exterior.buffer(.4))
    lines(g,land.exterior.intersection(unary_union(list(BR.values())).buffer(.01)),'rm-s-wall','walls-hidden')
floor('ship',ship,'rm-f-floor_built'); lines('ship',ship.exterior.difference(brctx),'rm-s-wall_built')
lines('ship',ship.exterior.intersection(brctx),'rm-s-wall_built','walls-hidden')
own={'west':'south-island','midw':'middle-islet','mide':'middle-islet','nw':'north-west-islet','ne':'north-east-islet','sw':'south-west-islet','plank':'ship','north':'north-island','nei':'north-east-islet','nwi':'north-west-islet'}
solid=unary_union([south,north,nei,swi,nwi,mid,ship])
for k,b in BR.items():
    floor(own[k],b,'rm-f-floor_built','floor-L1')
    c=[v for q,v in CTX.items() if q==k]
    e=b.exterior.difference(solid.buffer(.01))
    if c: e=e.difference(c[0].buffer(.6))
    lines(own[k],e,'rm-s-wall_built')
for k,c in CTX.items():
    g={'west':'south-island','north':'north-island','nei':'north-east-islet','nwi':'north-west-islet'}[k]
    # islet bridges start at the shore line
    if k in('nei','nwi'): c=c.difference(solid)
    floor(g,c,'rm-f-floor_built','context',' data-covered="no"')
for g,t in (('north-island',trails[:2]),('south-island',trails[2:])):
    for x in t: add(g,'walls','rm-s-trail',d(P(x),False),'wall')
def ledge(g,s,cls='rm-s-wall'): add(g,'walls',cls,d(P(s),False),'ledge')
ledge('south-island',"883,1092 877,1092 866,1098 856,1101 855,1113 848,1119 846,1125 850,1129 858,1132 859,1139 865,1149 871,1151 883,1149")
ledge('south-island',"921,1127 922,1136 923,1146")
ledge('south-island',"1160,1091 1173,1096"); ledge('south-island',"1190,1100 1186,1103 1177,1106")
ledge('north-island',"1126,834 1121,839 1109,841"); ledge('north-island',"1094,850 1103,851")
ledge('ship',"1214,1027 1221,1043",'rm-s-wall_built'); ledge('ship',"1226,1051 1228,1055",'rm-s-wall_built')
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n</svg>\n'  # the placed drawing holds the last round: keep its head only
body=''.join(f'<g id="{g}" data-name="{G[g]}">\n'+'\n'.join(v)+'\n</g>\n' for g,v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print(n[0])
