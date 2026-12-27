import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
# (area, id, points): each run starts where the one before it in the chain ends
A=[
("west-chamber","wall-tac94b","880,767 878,784 875,805 876,834 864,843 851,840 839,844 817,842 806,848 793,846 784,838"),
("west-chamber","wall-t87d23","784,838 777,829 771,830 765,837 766,846"),
("west-chamber","wall-tf5251","766,846 779,857 783,878 778,915 786,932 797,945 801,961 797,969 788,978 782,996 778,1039 784,1050 783,1060 777,1070 766,1078"),
("west-chamber","wall-t30717","766,1078 765,1083 771,1091 778,1092"),
("west-tunnel","wall-tafd02","778,1092 793,1077 814,1073 838,1076 853,1070 877,1083 886,1098 887,1114 884,1130 887,1150 886,1170 881,1186 875,1197 875,1217 880,1232 893,1243 908,1238 917,1229 940,1228 991,1227 1006,1226"),
("middle-chamber","wall-te8033","1006,1226 1036,1223 1056,1224 1075,1206"),
("middle-chamber","wall-tc758e","1075,1206 1082,1204 1107,1206 1124,1198"),
("middle-chamber","wall-t7a6c1","1124,1198 1137,1187 1153,1183 1161,1187 1170,1196 1187,1202 1229,1206"),
("middle-chamber","wall-t946cf","1229,1206 1248,1222 1268,1224 1290,1227"),
("east-tunnel","auto","1290,1227 1340,1227 1364,1230"),
("jungle-tunnel","wall-td0b0a","1364,1230 1388,1227 1398,1240 1396,1264 1397,1286 1395,1293"),
]
B=[
("west-chamber","wall-tcf536","914,767 909,782 911,794 905,811 888,835 882,855 880,875 884,890 882,924"),
("west-chamber","wall-tb1082","882,924 876,942 867,951 863,960 869,979"),
("west-chamber","wall-te3b8c","869,979 878,988 886,1005 884,1030 887,1038"),
("west-chamber","wall-tdce85","887,1038 902,1056 902,1076 906,1090"),
("west-tunnel","wall-tc1051","906,1090 909,1112 907,1122 907,1148 909,1162 907,1184 909,1200"),
("west-tunnel","wall-t4b4c7","909,1200 921,1204 950,1204 985,1206 998,1206 1018,1202 1029,1197"),
("middle-chamber","wall-t27fc4","1029,1197 1042,1173 1036,1158 1036,1145 1040,1134 1038,1112 1035,1094"),
("north-tunnel","auto","1035,1094 1026,1078 1014,1064 1010,1050 1007,1024"),
]
C=[
("north-tunnel","wall-t2d206","1042,1024 1043,1040 1040,1056 1046,1072 1047,1090"),
("middle-chamber","wall-tf8f2b","1047,1090 1056,1100 1069,1096 1081,1100 1117,1102 1134,1108"),
("middle-chamber","wall-tfa61f","1134,1108 1143,1117 1152,1121 1171,1115"),
("middle-chamber","wall-te6d47","1171,1115 1180,1106 1197,1098 1222,1100"),
("middle-chamber","wall-t426e3","1222,1100 1234,1106 1241,1105 1264,1090"),
("east-tunnel","wall-te2891","1264,1090 1267,1078 1269,1062 1267,1048 1267,1000 1271,986 1268,974 1261,957 1237,942 1222,948 1198,945 1177,949"),
("east-chamber","wall-tea9cc","1177,949 1162,964 1155,962 1150,955 1151,949"),
("east-chamber","wall-t11b91","1151,949 1159,944 1168,929 1168,921 1162,911 1168,875 1166,855 1164,835"),
("east-chamber","wall-tb86ba","1164,835 1148,817 1140,803 1138,790 1139,780 1135,767"),
]
D=[
("east-chamber","wall-tc2fdd","1170,767 1174,784 1172,804 1174,834"),
("east-chamber","wall-tb6c36","1174,834 1184,844 1197,840 1209,844 1234,847 1255,843"),
("east-chamber","wall-te16f3","1255,843 1270,828 1277,829 1283,836 1281,843"),
("east-chamber","wall-ta60bf","1281,843 1270,853 1264,870 1270,880 1268,902 1270,909 1286,928"),
("east-chamber","wall-tdbd1f","1286,928 1286,948 1292,966"),
("east-tunnel","auto","1292,966 1293,985 1291,996 1291,1055 1294,1064 1291,1079"),
("middle-chamber","wall-ted7c7","1291,1079 1285,1100 1287,1120 1274,1132 1270,1139 1268,1159 1262,1173 1275,1197 1292,1204 1305,1207 1320,1205 1347,1203 1385,1203 1397,1194 1406,1189 1418,1194 1428,1206 1430,1222 1426,1243 1421,1262 1418,1276 1420,1293"),
]
def chain(L):
    out=[]
    for _,i,s in L:
        p=P(s)
        if out: assert out[-1]==p[0],(i,out[-1],p[0]); p=p[1:]
        out+=p
    return out
d=lambda p:"M"+" L".join(f"{x},{y}" for x,y in p)
a,b,c,e=map(chain,(A,B,C,D))
# one ring: down A, up D, down C reversed..., all openings closed at the data's cut
ring=a+e[::-1]+c[::-1]+b[::-1]
g={k:[] for k in ["caves","west-chamber","west-tunnel","north-tunnel","middle-chamber","east-chamber","east-tunnel","jungle-tunnel"]}
g["caves"].append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d(ring)} Z"/>')
ctx={"floor-2":("west-chamber","880,767 914,767 921,748 925,728 886,728 883,748"),
"floor-3":("north-tunnel","1007,1024 1042,1024 1040,1004 1038,984 1003,984 1006,1004"),
"floor-4":("east-chamber","1135,767 1170,767 1170,748 1168,728 1133,728 1134,748"),
"floor-5":("jungle-tunnel","1395,1293 1420,1293 1420,1334 1395,1334")}
for i,(ar,s) in ctx.items(): g[ar].append(f'<path id="{i}" class="rm-f-floor_field" data-layer="context" d="{d(P(s))} Z"/>')
n=0
for L in (A,B,C,D):
    for ar,i,s in L:
        if i=="auto": n+=1; i=f"wall-{n}"
        g[ar].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(P(s))}"/>')
t=open('drawing.svg').read()
body="".join(f'<g id="{k}" data-name="{k.replace("-"," ").capitalize()}">\n'+"\n".join(v)+"\n</g>\n" for k,v in g.items())
open('out/drawing.svg','w').write(t.replace("</svg>",body+"</svg>"))
