import math,re,subprocess
C=(1024,1228)
def pt(a,r): t=math.radians(a);return C[0]+r*math.sin(t),C[1]-r*math.cos(t)
def poly(s): return [tuple(map(float,p.split(','))) for p in s.split()]
def hit(a,pl):
    t=math.radians(a);d=(math.sin(t),-math.cos(t))
    for (x1,y1),(x2,y2) in zip(pl,pl[1:]):
        ex,ey=x2-x1,y2-y1;den=d[0]*ey-d[1]*ex
        if abs(den)<1e-9: continue
        wx,wy=x1-C[0],y1-C[1]
        s=(wx*ey-wy*ex)/den;u=(wx*d[1]-wy*d[0])/den
        if s>0 and -1e-6<=u<=1+1e-6:return s
D=open('drawing.svg').read()
def wall(i):
    d=re.search(r'id="%s"[^>]* d="([^"]*)"'%i,D).group(1)
    return poly(d.replace('M','').replace('L','').replace('Z',''))
outer=wall('wall-t163c3')+wall('wall-t2c9d1')[1:]+wall('wall-t73097')[1:]
inner=wall('wall-t10c6e')+wall('wall-t98850')[4:7][::-1]
# the hall wall behind the west basin, then south
bw=wall('wall-t98850'); inner=wall('wall-t10c6e')+[(686,1338),(708,1390),(736,1433)]+wall('wall-t5a022')[1:]+wall('wall-1')[1:]+wall('wall-t1be32')[::-1][1:5]
eout=wall('wall-t95ea3'); ein=[(1327,1026)]+wall('ledge-t3de65')+[(1380,1228)]
def treads(a0,a1,I,O,step,gap=2):
    n=round(abs(a1-a0)/step);s=[]
    for k in range(n+1):
        a=a0+(a1-a0)*k/n;i=hit(a,I);o=hit(a,O)
        if i is None or o is None: print('miss',a,i,o);continue
        p,q=pt(a,i+gap),pt(a,o-gap);s.append('M%.1f,%.1f L%.1f,%.1f'%(*p,*q))
    return ' '.join(s)
def arc(r,a0,a1,cls='rm-s-stair',id='',layer='stairs'):
    p,q=pt(a0,r),pt(a1,r)
    return f'<path id="{id}" class="{cls}" data-layer="{layer}" d="M{p[0]:.0f},{p[1]:.0f} A{r},{r} 0 {int(a1-a0>180)} 1 {q[0]:.0f},{q[1]:.0f}"/>'
S=0.757
G={k:[] for k in('hall','gate-way','stairs-west','stairs-east','north-room')}
G['stairs-west'].append(f'<path id="stairs.spiral" class="rm-s-stair" data-layer="stairs" d="{treads(323,180,inner,outer,S)}"/>')
G['stairs-east'].append(f'<path id="stairs.spiral-east" class="rm-s-stair" data-layer="stairs" d="{treads(180-S,135,inner,outer,S)}"/>')
E=treads(56.5,89.6,ein,eout,S)
G['hall'].append(f'<path id="stairs.basement" class="rm-s-stair" data-layer="stairs" d="{E}"/>')
def P(id,cls,layer,d): return f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{d}"/>'
c=re.search(r'id="wall-t6eeac"[^>]* d="([^"]*)"',D).group(1)
G['hall'].append(P('water.basin','rm-f-pond','water',c))
for n,w in(('west','wall-t98850'),('east','wall-tf42ce')):
    G['hall'].append(P('water.basin-'+n,'rm-f-pond','water',re.search(f'id="{w}"[^>]* d="([^"]*)"',D).group(1)))
G['hall'].append('<path id="basin.rim" class="rm-s-decoration" data-layer="landmarks" d="M1024,1128 A100,100 0 0 1 1024,1328 M1024,1328 A100,100 0 0 1 1024,1128"/>')
G['hall'].append('<circle id="basin.light" class="rm-s-water_edge" data-layer="landmarks" cx="1024" cy="1228" r="26"/>')
for i,(x,y) in enumerate([(886,1090),(1162,1090),(886,1366),(1162,1366),(945,1149),(1103,1149),(945,1307),(1103,1307)]):
    k=12
    G['hall'].append(P(f'paving.{i+1}','rm-s-stair','stairs',f'M{x},{y-k} L{x+k},{y} L{x},{y+k} L{x-k},{y} Z'))
# root: the bark's inner line and the cracks in the floor
G['hall'].append(P('root.trunk','rm-f-ink_deco','landmarks',"M1277,1145 Q1285,1141 1287,1128 Q1288,1120 1285,1114 L1276,1106 L1281,1101 L1290,1107 Q1294,1098 1304,1089 L1309,1093 L1314,1089 L1318,1096 L1325,1099 Q1315,1110 1314,1122 Q1314,1136 1331,1143 L1320,1144 L1312,1141 L1310,1154 L1304,1144 L1296,1148 L1290,1144 Z"))
G['hall'].append(P('root.bark','rm-f-ink','landmarks',"M1305,1096 Q1296,1106 1295,1118 Q1295,1130 1291,1139 Q1299,1130 1298,1119 Q1299,1107 1305,1096 Z M1314,1099 Q1304,1110 1304,1122 Q1304,1132 1307,1140 Q1309,1132 1307,1122 Q1308,1110 1314,1099 Z M1292,1110 Q1289,1115 1291,1122 Q1293,1116 1292,1110 Z"))
G['hall'].append(P('root.crack','rm-s-detail','decorations',"M1259,1128 L1246,1132 L1238,1145 L1222,1162"))
G['hall'].append(P('root.block','rm-f-paper rm-s-decoration','landmarks',"M1256,1154 L1266,1151 L1279,1173 L1277,1187 Z"))
def arc2(r,a0,a1):
    p,q=pt(a0,r),pt(a1,r)
    return f'M{p[0]:.0f},{p[1]:.0f} A{r},{r} 0 {int(a1-a0>180)} 1 {q[0]:.0f},{q[1]:.0f}'
G['hall'].append(P('step.ring','rm-s-stair','stairs',' '.join(arc2(320,a,b) for a,b in((27.5,62),(77.5,105.5),(121,132.5),(137,159),(201,223),(227.5,239),(254.5,266),(274,332.5)))))
G['hall'].append(P('step.north-east','rm-s-stair','stairs',arc2(339,27.5,54)+' M1284,1040 L1313,1018 L1334,1042'))
G['hall'].append(P('step.south','rm-s-stair','stairs','M910,1525 A154,154 0 0 1 1138,1525 M937,1535 A126,126 0 0 1 1111,1535'))
for n,f in(('west',lambda x:x),('east',lambda x:2048-x)):
    if n=='west': G['hall'].append(P('turret.north-west','rm-s-detail','landmarks','M668,1210 A18,18 0 0 1 668,1246'))
    G['hall'].append(P('turret.south-'+n,'rm-s-detail','landmarks',f'M{f(763)},1465 A18,18 0 0 {int(n=="west")} {f(787)},1489'))
G['gate-way'];
def st(id,x0,x1,ys): return P(id,'rm-s-stair','stairs',' '.join(f'M{x0},{y} L{x1},{y}' for y in ys))
nr=G['north-room']
nr.append(P('counter','rm-f-paper rm-s-decoration','decorations',"M973,816 L1010,816 L1054,818 L1098,824 L1149,834 L1145,843 L1098,836 L1054,831 L1010,830 L973,831 Z"))
nr.append(P('cabinet','rm-f-paper rm-s-decoration','decorations','M962,708 L987,708 L987,720 L962,720 Z'))
for i,(x,y) in enumerate([(957,819),(902,919)]):
    nr.append(f'<use id="plant.{i+1}" href="#rm-bush-3" data-layer="decorations" x="{x-12.8:.1f}" y="{y-12:.1f}" width="25.6" height="20"/>') if 0 else nr.append(f'<use id="plant.{i+1}" href="#rm-tuft" data-layer="decorations" x="{x-12}" y="{y-10}" width="24" height="16"/>')
s=re.sub(r'(<g id="[^"]*" data-name="[^"]*">\n).*?(</g>)',r'\1\2',open('decor.svg').read(),flags=re.S)
for k,v in G.items(): s=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda m:m.group(1)+''.join(x+'\n' for x in v),s)
open('out/decor.svg','w').write(s)
