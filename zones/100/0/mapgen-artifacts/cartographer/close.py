import re
p='out/drawing.svg'; s=open(p).read()
def pts(t): return [tuple(map(int,a.split(','))) for a in t.split()]
def ring(t): return 'M'+' L'.join('%d,%d'%q for q in pts(t))+' Z'
def line(t): return 'M'+' L'.join('%d,%d'%q for q in pts(t))
rings={
'wall-t85b26':("842,768 848,753 862,747 878,752 894,750 905,755 924,760 930,760 934,765 935,771 931,776 927,776 904,780 894,785 878,783 862,788 848,783",['wall-t7412a']),
'wall-t89090':("888,1091 889,1085 893,1080 903,1078 918,1074 927,1066 935,1070 939,1081 950,1087 953,1097 967,1102 980,1107 992,1112 1004,1114 1020,1113 1026,1113 1030,1117 1031,1123 1027,1127 1020,1126 1004,1126 986,1129 969,1134 960,1140 952,1134 940,1127 940,1114 933,1105 918,1102 907,1101 892,1096",['wall-tf7b7f','wall-tc003b']),
'wall-t4cf82':("920,1280 923,1273 928,1272 940,1267 949,1266 958,1259 965,1265 979,1273 983,1286 1000,1298 1010,1298 1022,1304 1040,1306 1052,1306 1059,1304 1063,1309 1062,1315 1058,1320 1052,1319 1040,1318 1022,1320 1016,1323 1000,1324 989,1333 984,1322 972,1318 973,1304 957,1299 950,1293 936,1291 928,1287 923,1285",['wall-t3dabb','wall-t4c712']),
'wall-t9a1e4':("888,991 891,986 897,985 912,983 928,985 933,986 935,991 933,998 928,999 912,1001 897,1000 891,998",['wall-t760d2']),
'wall-te07e3':("1015,1024 1017,1019 1024,1017 1038,1018 1052,1016 1060,1018 1063,1025 1060,1030 1052,1032 1038,1030 1024,1032 1017,1030",['wall-tc0f60']),
}
lines={
'wall-10':("935,771 941,775 947,781 949,788 953,797",'wall-3'),
'wall-tb0847':("964,794 973,793 978,787 981,780 988,775",'wall-2'),
'wall-6':("868,964 877,967 883,973 885,980 891,986",'wall-9'),
'wall-1':("996,998 1005,999 1011,1005 1013,1012 1017,1019",'wall-t11f21'),
'wall-5':("1085,1158 1077,1164 1074,1171 1069,1177 1064,1181",'wall-13'),
}
def el(i):
    m=re.search(r'<path id="%s"[^>]*? d="([^"]*)"/>\n'%i,s); assert m,i; return m
def drop(i):
    global s; m=el(i); s=s[:m.start()]+s[m.end():]; return m.group(1)
def setd(i,d):
    global s; m=el(i); s=s[:m.start(1)]+d+s[m.end(1):]; return m.group(1)
def norm(d): return frozenset(re.findall(r'\d+,\d+',d))
fd=el('floor-1').group(1)
subs=[x.strip() for x in re.findall(r'M[^Z]*Z',fd)]
def unhole(d):
    k=[x for x in subs if norm(x)==norm(d)]; assert len(k)==1,(d,k); subs.remove(k[0])
for i,(t,gone) in rings.items():
    unhole(setd(i,ring(t)))
    for g in gone: unhole(drop(g))
    subs.append(ring(t))
for i,(t,g) in lines.items(): setd(i,line(t)); drop(g)
# rock te37dc joins the hill east of it, which is part of the east cliff
unhole(drop('wall-te37dc'))
old="L1139,1137 L1141,1146 L1139,1154 L1141,1163"
new="L1139,1137 L1128,1141 L1116,1146 L1104,1143 L1092,1145 L1086,1144 L1082,1148 L1082,1154 L1085,1158 L1092,1159 L1104,1161 L1116,1158 L1128,1163 L1141,1163"
assert old in subs[0]; subs[0]=subs[0].replace(old,new)
c=el('wall-tb183b').group(1); assert old in c; setd('wall-tb183b',c.replace(old,new))
setd('floor-1',' '.join(subs))
s=re.sub(r'<g id="hillocks".*?</g>\n','',s,flags=re.S)
m=el('wall-tbffc1')
s=s[:m.end()]+'<path id="ledge-6" class="rm-s-wall" data-layer="walls" d="M694,973 L694,980"/>\n'+s[m.end():]
open(p,'w').write(s)
