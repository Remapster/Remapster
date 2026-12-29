import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
# outer edge, north lip of the west way round to the north lip of the southeast way
N=[('west-halls','wall-ta63b7','852,926 857,922 865,921 873,925 884,933 896,935 903,935 905,945 905,955 903,966 903,988'),
('west-halls','wall-tcdcb8','903,988 913,989 922,986 934,987 944,993 951,998 968,999 970,1010 968,1025 967,1037 962,1046 964,1053 975,1054'),
('north-arena','wall-tb7476','975,1054 1002,1053 1010,1048 1018,1042 1026,1037 1034,1040 1053,1039 1064,1041 1069,1037 1070,1011 1069,1003 1061,997 1054,989 1043,987 1026,987 1023,973 1021,966 1021,953 1017,942 1016,931 1010,927 1001,930 993,924 961,924 957,903 956,882 974,878 985,874 1016,870 1029,871 1040,875 1061,876 1066,894 1073,911 1074,946 1069,959 1067,967 1071,977 1074,989 1081,997 1081,1008 1082,1030 1086,1038'),
('east-hall','wall-t60766','1086,1038 1100,1039 1110,1037 1121,1036 1135,1039 1137,1048 1138,1060 1150,1073 1150,1085 1147,1098 1153,1107 1159,1119 1153,1133 1145,1142 1146,1158 1150,1165 1149,1175'),
('southeast-arena','wall-t62315','1149,1175 1139,1190 1138,1209'),
('southeast-arena','wall-t720c6','1138,1209 1125,1210 1112,1208 1104,1208 1097,1213 1096,1224 1094,1233 1095,1243 1108,1245')]
S=[('southwest-arena','wall-t1893a','1108,1259 1101,1262 1089,1260 1077,1252 1068,1248 1055,1248 1054,1236 1055,1214 1040,1210 1028,1209 1015,1209 1010,1207 1005,1204 993,1199 985,1195 966,1195 950,1194 938,1191 920,1184 893,1174 892,1153 893,1137 910,1132 928,1127 938,1118 942,1108 942,1078 940,1068 932,1057 925,1048 928,1033 929,1006 926,1003 914,1003 908,1006 896,1004 883,995 865,994'),
('west-halls','wall-tbcd49','865,994 863,982 863,970 865,960 865,941 862,938 852,938')]
I=[('southwest-arena','wall-t010ee','955,1075 960,1068 987,1066 1000,1072 1006,1079 1006,1096 1000,1103 994,1116 991,1124 990,1130 991,1141 992,1158 993,1171 988,1180 968,1183 955,1181 950,1174 943,1168 939,1156 943,1147 942,1138 946,1126 952,1122 953,1110 952,1099 954,1090'),
('southeast-arena','wall-tb3f3e','1018,1078 1024,1076 1040,1080 1053,1082 1090,1081 1112,1082 1118,1079 1133,1079 1134,1094 1142,1113 1143,1126 1138,1132 1135,1143 1133,1167 1122,1168 1103,1167 1097,1161 1096,1111 1092,1104 1083,1105 1059,1103 1042,1104 1026,1105 1019,1099'),
('southeast-arena','wall-t630c1','1038,1144 1052,1144 1056,1150 1056,1162 1052,1167 1038,1167 1032,1162 1032,1150')]
d=lambda p:'M'+' L'.join(f'{x},{y}' for x,y in p)
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
ring=[]
for _,_,s in N+S:
    for p in P(s):
        if not ring or ring[-1]!=p: ring.append(p)
fl=d(ring)+' Z'
for _,_,s in I:
    p=P(s)
    if area(p)*area(ring)>0:p=p[::-1]
    fl+=' '+d(p)+' Z'
g={k:[] for k in ('valley-floor','west-halls','north-arena','east-hall','southwest-arena','southeast-arena')}
F='class="rm-f-floor_field"'
g['valley-floor']=[f'<path id="floor-1" {F} data-layer="floor-L0" d="{fl}"/>',
 f'<path id="floor-2" {F} data-layer="context" data-covered="no" d="M852,926 L818,925 L818,939 L852,938 Z"/>',
 f'<path id="floor-3" {F} data-layer="context" data-covered="no" d="M1108,1245 L1142,1244 L1142,1260 L1108,1259 Z"/>']
for L,z in((N+S,''),(I,' Z')):
    for a,i,s in L: g[a].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(P(s))}{z}"/>')
for i,p in(('ledge-1','991,1124 995,1126 998,1131 998,1138 996,1142'),('ledge-2','1010,1207 1014,1204 1018,1201 1026,1201 1031,1204')):
    g['southeast-arena'].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(P(p))}"/>')
t=open('out/drawing.svg').read()
t=t[:t.index('</defs>')+7]+'\n'
names={'valley-floor':'Valley Floor','west-halls':'West Halls','north-arena':'North Arena','east-hall':'East Hall','southwest-arena':'Southwest Arena','southeast-arena':'Southeast Arena'}
for k,v in g.items(): t+=f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n'
open('out/drawing.svg','w').write(t+'</svg>\n')
