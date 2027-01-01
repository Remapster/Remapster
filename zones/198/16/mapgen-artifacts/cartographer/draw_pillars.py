import re
P=[('west-caves','floor-2','1158,890 1164,890 1167,894 1166,898 1162,901 1157,898 1155,893'),
('east-caves','floor-3','1186,1026 1191,1027 1194,1031 1192,1036 1188,1036 1184,1032'),
('east-caves','floor-3','1139,1053 1145,1054 1149,1058 1148,1063 1143,1065 1137,1062 1137,1057'),
('east-caves','floor-3','1165,1065 1170,1067 1171,1072 1167,1075 1162,1074 1161,1069'),
('east-caves','floor-3','1100,1074 1106,1074 1109,1079 1107,1085 1101,1086 1097,1082 1097,1077'),
('east-caves','floor-3','1123,1084 1129,1085 1132,1089 1130,1094 1125,1096 1121,1093 1120,1088'),
('east-caves','floor-3','1337,1020 1343,1021 1344,1026 1341,1030 1336,1029 1334,1024'),
('east-caves','floor-3','1306,1110 1312,1111 1312,1116 1309,1121 1304,1120 1302,1115'),
('east-caves','floor-3','1370,1019 1375,1021 1377,1026 1374,1031 1368,1031 1365,1026'),
('east-caves','floor-3','1404,1027 1409,1027 1411,1031 1409,1036 1404,1037 1401,1032')]
s=open('out/drawing.svg').read(); assert 'id="wall-10"' not in s
def area(p): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
for n,(g,f,t) in enumerate(P,10):
    m=re.search(r'(<path id="%s"[^>]*? d=")([^"]*)'%f,s)
    sub=[[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',x)] for x in m[2].split('M')[1:]]
    pts=[tuple(map(float,q.split(','))) for q in t.split()]
    # a hole runs against the outer ring, right under either fill rule
    hole=pts if area(pts)*area(sub[0])<0 else pts[::-1]
    d=lambda p:'M'+' L'.join('%g,%g'%q for q in p)+' Z'
    s=s[:m.end()]+' '+d(hole)+s[m.end():]
    i=s.index('</g>',s.index('<g id="%s"'%g))
    s=s[:i]+'<path id="wall-%d" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%(n,d(pts))+s[i:]
open('out/drawing.svg','w').write(s)
