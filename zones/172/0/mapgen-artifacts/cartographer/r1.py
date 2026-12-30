p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
W="1051,1141 1053,1135 1058,1129 1058,1126 1056,1123 1056,1117 1053,1113 1052,1108".split()
E_="1189,1099 1187,1104 1182,1109 1181,1112 1183,1117 1184,1122 1187,1127 1187,1130 1189,1134".split()
S="1142,1189 1138,1187 1134,1186 1130,1182 1126,1181 1119,1184 1114,1186 1108,1188".split()
j=lambda q:' '.join('L'+x for x in q)
f0=s.index('<path id="floor-9"'); f1=s.index('/>',f0)
fl=s[f0:f1]; old=fl
for a,b in (("L1186,1094 L1193,1106 L1193,1118 L1188,1138","L1186,1094 "+j(E_)+" L1188,1138"),
 ("L1145,1187 L1136,1192 L1122,1193 L1108,1188","L1145,1187 "+j(S)),
 ("L1054,1146 L1048,1136 L1047,1122 L1052,1108","L1054,1146 "+j(W))):
    assert fl.count(a)==1; fl=fl.replace(a,b)
s=s.replace(old,fl)
r('d="M1005,1452 L994,1452 L986,1445 L985,1438 L990,1431 L999,1428 L1005,1428 L1039,1427','d="M1005,1428 L1039,1427')
new=''
for i,q in ((7,W),(8,E_),(9,S)):
    new+=f'<path id="ledge-{i}" class="rm-s-wall" data-layer="walls" d="M{j(q)[1:]}"/>\n'
new+='<path id="wall-11" class="rm-s-wall" data-layer="walls" data-pit="1" d="M1005,1452 L994,1452 L986,1445 L985,1438 L990,1431 L999,1428 L1005,1428 L1010,1436 L1008,1443 Z"/>\n'
k=s.rindex('</g>\n</svg>'); s=s[:k]+new+s[k:]
open(p,'w').write(s)
