s=open('scratch/gen.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("[::-1][1:4]","[::-1][1:5]")
r("treads(180-S,135.5,","treads(180-S,135,")
r("ein=wall('ledge-t3de65')","ein=[(1327,1026)]+wall('ledge-t3de65')")
r("treads(62,89.5","treads(56.5,89.6")
r('<circle id="basin.rim" class="rm-s-decoration" data-layer="landmarks" cx="1024" cy="1228" r="102"/>','<path id="basin.rim" class="rm-s-decoration" data-layer="landmarks" d="M1024,1128 A100,100 0 0 1 1024,1328 M1024,1328 A100,100 0 0 1 1024,1128"/>')
i=s.index("G['hall'].append(P('root.foot'");j=s.index("G['gate-way'];")
s=s[:i]+'''G['hall'].append(P('root.bark','rm-s-detail','landmarks',"M1272,1127 L1281,1103 L1294,1092 L1306,1092 L1326,1108 L1326,1140 L1306,1154 L1281,1143 Z M1286,1126 L1292,1109 L1303,1105 L1314,1114 L1314,1132 L1304,1139 L1291,1135 Z"))
G['hall'].append(P('root.crack','rm-s-detail','decorations',"M1259,1128 L1246,1132 L1238,1145 L1222,1162 M1229,1077 L1256,1081 L1250,1106 L1234,1118 Z"))
def arc2(r,a0,a1):
    p,q=pt(a0,r),pt(a1,r)
    return f'M{p[0]:.0f},{p[1]:.0f} A{r},{r} 0 {int(a1-a0>180)} 1 {q[0]:.0f},{q[1]:.0f}'
G['hall'].append(P('step.ring','rm-s-stair','stairs',' '.join(arc2(320,a,b) for a,b in((27.5,54),(63.5,75.5),(106.5,120),(120.5,133),(137,159),(201,223),(227,239.5),(254,266),(274,332.5)) if b-a>5 and (a,b)!=(120.5,133))+' '+arc2(320,122,133)))
G['hall'].append(P('step.north-east','rm-s-stair','stairs',arc2(339,27.5,54)+' M1284,1040 L1313,1018 L1334,1042'))
G['hall'].append(P('step.south','rm-s-stair','stairs','M910,1525 A154,154 0 0 1 1138,1525 M937,1535 A126,126 0 0 1 1111,1535'))
for n,f in(('west',lambda x:x),('east',lambda x:2048-x)):
    if n=='west': G['hall'].append(P('turret.north-west','rm-s-detail','landmarks','M668,1210 A18,18 0 0 1 668,1246'))
    G['hall'].append(P('turret.south-'+n,'rm-s-detail','landmarks',f'M{f(763)},1465 A18,18 0 0 {int(n=="west")} {f(787)},1489'))
'''+s[j:]
k=s.index("G['hall'].append(st('step.door'");s=s[:k]+s[s.index("nr=G["):]
k=s.index("nr.append(P('counter.step'");s=s[:k]+s[s.index("nr.append(P('cabinet'"):]
r("L1149,834 L1146,844","L1152,835 L1149,844")
open('scratch/gen.py','w').write(s)
import json
json.dump({"units":"px","labels":[{"id":"exit.windurst-walls","type":"exit","style":"label.exit.city","link":{"zone":239},"anchor":{"map":[1024,1784]},"label":{"text":"Windurst Walls","offset":[0,112],"align":"center"},"arrow":{"angle":90,"gap":6,"length":40},"note":"brief: Exits, Windurst Walls (239) at the south gate (1024, 1714); no zone line in the data, so placed by hand (E-04)"}]},open('out/labels.json','w'),indent=1)
