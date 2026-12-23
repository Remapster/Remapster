import re
W='rm-s-wall_built'; N='rm-s-wall'
areas=[('ring','Ring over the great hall'),('north-passage','North Passage'),('northwest-hall','Northwest Hall'),('northeast-hall','Northeast Hall'),('west-passage','West Passage'),('east-passage','East Passage'),('south-hall','South Hall'),('southeast-passage','Southeast Passage'),('idol-room','Idol Room'),('ring-room','Ring Room')]
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
# area, id, class, points, closed
L=[
('north-passage','wall-t1feae',W,'986,768 986,730 1126,730 1126,915'),
('north-passage','wall-t3dcdf',W,'998,768 998,742 1114,742 1114,915'),
('northeast-hall','wall-t0053a',W,'1126,915 1190,915 1197,922 1197,1002 1190,1002 1190,1050'),
('northeast-hall','wall-tce2cb',W,'1114,915 1046,915 1046,922 1005,922 986,941 986,967'),
('northeast-hall','wall-t35366',W,'998,967 998,947 1011,934 1046,934 1046,941 1171,941 1171,1002 1178,1002 1178,1101 1165,1114 1126,1114'),
('northwest-hall','wall-tc266a',W,'896,858 915,858 915,854 941,854 941,934 934,941 877,941 877,986 904,986'),
('northwest-hall','wall-t85480',W,'896,870 915,870 915,915 858,915 851,922 851,1002 877,1002 877,998 904,998'),
('west-passage','wall-t15c1d',W,'904,1043 854,1043 854,1050 751,1050 742,1041 730,1041 721,1050 721,1062 730,1071 730,1126 832,1126'),
('west-passage','wall-tca2eb',W,'832,1114 742,1114 742,1071 751,1062 854,1062 854,1069 904,1069'),
('east-passage','wall-t1457c',W,'1190,1050 1297,1050 1306,1041 1306,998 1280,998'),
('east-passage','wall-t1cc68',W,'1280,986 1318,986 1318,1041 1327,1050 1327,1062 1318,1071 1306,1071 1297,1062 1190,1062'),
('southeast-passage','wall-t6f01a',W,'1190,1062 1190,1106 1170,1126 1126,1126 1126,1178 1152,1178'),
('southeast-passage','wall-t6a364',W,'1126,1114 1126,1071 1135,1062 1135,1050 1126,1041 1114,1041 1105,1050 1105,1062 1114,1071 1114,1178 1069,1178 1050,1197 1050,1235'),
('southeast-passage','wall-t1fad7',W,'1152,1190 1075,1190 1062,1203 1062,1235'),
('south-hall','wall-td142b',W,'1050,1235 1005,1235 1005,1174 979,1174 979,1178 947,1178 934,1165 934,1145'),
('south-hall','wall-t2f133',W,'922,1145 922,1171 941,1190 979,1190 979,1254 986,1261 1130,1261 1130,1235 1062,1235'),
('ring-room','wall-t30efd',W,'1016,1126 1041,1126 1050,1135 1062,1135 1071,1126 1071,1114 1062,1105 1062,1081'),
('ring-room','wall-t82069',W,'1050,1080 1050,1105 1041,1114 1016,1114'),
('idol-room','wall-t89486',W,'1080,998 1105,998 1114,1007 1126,1007 1135,998 1135,986 1126,977 1114,977 1105,986 1080,986'),
('ring','wall-t9c811',N,'986,967 966,967 947,968 938,969 928,967 915,967 907,972 904,979 904,986'),
('ring','wall-tda7f2',N,'904,998 905,1008 904,1019 904,1030 905,1036 904,1043'),
('ring','wall-t125d0',N,'904,1069 905,1077 904,1088 904,1101 905,1110 904,1120 904,1133 908,1141 914,1144 922,1145'),
('ring','wall-t0f16f',N,'934,1145 945,1143 960,1145 973,1145 984,1144 1005,1145 1012,1141 1016,1134 1016,1126'),
('ring','wall-t43c55',N,'1016,1114 1015,1104 1017,1095 1017,1088 1019,1082 1033,1081 1041,1079 1050,1080'),
('ring','wall-t8b974',N,'1062,1081 1070,1080 1076,1077 1080,1069 1080,1056 1079,1048 1080,1037 1080,1018 1079,1008 1080,998'),
('ring','wall-td0286',N,'1080,986 1080,978 1076,971 1069,967 1056,967 1043,969 1032,967 1018,967 1008,969 998,967'),
]
RING=[('ledge-ta99fa','922,1090 925,1101 922,1114 924,1124 934,1126 947,1123 960,1126 973,1123 986,1126 996,1124 998,1114 995,1101 998,1086 996,1065 992,1064 979,1063 957,1065 941,1063 934,1064 928,1069 924,1077'),
('ledge-te9bf9','1062,1026 1059,1037 1062,1050 1060,1060 1050,1062 1037,1059 1022,1062 1015,1059 1010,1048 979,1049 963,1047 941,1049 934,1048 928,1043 924,1034 922,1024 925,1011 922,998 924,988 934,986 947,989 958,986 973,989 986,986 1011,989 1022,986 1037,989 1050,986 1060,988 1062,998 1059,1011')]
# chain the walls (and the gaps at open ends) into closed floor boundaries
opens=[('986,768','998,768'),('896,858','896,870'),('832,1126','832,1114'),('1280,998','1280,986'),('1152,1178','1152,1190')]
segs=[P(l[3]) for l in L]+[P(' '.join(o)) for o in opens]
loops=[]
while segs:
    c=segs.pop(0)
    while c[0]!=c[-1]:
        for i,s in enumerate(segs):
            if s[0]==c[-1]: c+=s[1:];break
            if s[-1]==c[-1]: c+=s[::-1][1:];break
        else: raise SystemExit(f'open chain at {c[-1]}')
        segs.pop(i)
    loops.append(c[:-1])
print('loops',[len(l) for l in loops])
d=lambda p,z='':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
fl=' '.join(d(l,' Z') for l in loops+[P(r[1]) for r in RING])
ctx={'north-passage':['986,768 998,768 998,782 986,782'],'northwest-hall':['896,858 896,870 884,870 884,858'],'west-passage':['832,1114 832,1126 846,1126 846,1114'],'east-passage':['1280,986 1280,998 1266,998 1266,986'],'southeast-passage':['1152,1178 1152,1190 1166,1190 1166,1178']}
out={a:[] for a,_ in areas}
F='rm-f-floor_built'; n=1
out['ring'].append(f'<path id="floor-1" class="{F}" data-layer="floor-L0" fill-rule="evenodd" d="{fl}"/>')
for a,v in ctx.items():
    for p in v:
        n+=1; out[a].append(f'<path id="floor-{n}" class="{F}" data-layer="context" d="{d(P(p)," Z")}"/>')
for a,i,c,p in L: out[a].append(f'<path id="{i}" class="{c}" data-layer="walls" d="{d(P(p))}"/>')
for i,p in RING: out['ring'].append(f'<path id="{i}" class="{N}" data-layer="walls" d="{d(P(p)," Z")}"/>')
out['idol-room'].append(f'<path id="ledge-t4d7e6" class="{W}" data-layer="walls" d="M1118,996 L1122,998 L1126,998 L1130,994 L1130,990 L1126,986 L1122,986 L1118,988"/>')
for i,p in (('wall-tea386','1087,1235 1087,1242'),('wall-1','1087,1254 1087,1261')):
    out['south-hall'].append(f'<path id="{i}" class="{W}" data-layer="walls" d="{d(P(p))}"/>')
s=open('drawing.svg').read()
g='\n'.join(f'<g id="{a}" data-name="{nm}">\n'+'\n'.join(out[a])+'\n</g>' for a,nm in areas)
open('out/drawing.svg','w').write(s.replace('</svg>',g+'\n</svg>'))
