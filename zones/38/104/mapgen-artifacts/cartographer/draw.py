import re
from shapely.geometry import Polygon,Point
from shapely.geometry.polygon import orient
s=open('walls.svg').read()
T={}
for m in re.finditer(r'<path id="(wall-t\w+)"([^>]*?) d="([^"]+)"',s):
    n=[int(round(float(x))) for x in re.findall(r'-?\d+\.?\d*',m[3])]
    T[m[1]]=list(zip(n[::2],n[1::2]))
def P(t): return [tuple(map(int,p.split(','))) for p in t.split()]
def simp(pts,tol=1.2): return [(int(x),int(y)) for x,y in Polygon(pts).simplify(tol).exterior.coords[:-1]]
def d(pts,z=True): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
A=[
('north-west','North-western area','wall-tf7d1d',[],(864,464),[(0,'734,522 739,522 743,525 742,529 739,533 735,534 731,531 730,527'),(0,'727,543 731,545 731,549 730,553 727,554 725,552 724,547'),(0,'781,628 784,630 784,633 782,637 779,638 776,636 775,633 778,631')]),
('north-east','North-eastern area','wall-ta675b',[],(1312,656),[(0,'1141,594 1145,596 1145,604 1142,606 1139,604 1138,598'),(0,'1182,613 1186,613 1187,617 1188,621 1185,622 1182,618 1181,616'),(0,'1205,604 1210,604 1211,608 1209,611 1206,612 1203,610 1203,606'),(0,'1229,609 1231,613 1232,616 1231,619 1228,620 1224,619 1222,614 1224,610'),(0,'1203,638 1205,640 1208,641 1209,646 1206,648 1203,646 1203,643 1200,641 1201,639'),('wall-t42845',None),(0,'1172,699 1176,700 1178,702 1182,701 1183,704 1182,707 1178,707 1175,710 1171,710 1168,708 1167,704 1169,700'),(0,'1179,729 1182,732 1182,735 1179,740 1176,739 1175,733 1176,730')]),
('west','Western area','wall-ta0b8c',['wall-t20f3c'],(800,912),[]),
('east','Eastern area','wall-t68162',[],(1248,912),[('wall-tfd844',None),('wall-td152e',None),('wall-td49d5','1138,1075 1141,1076 1142,1080 1145,1081 1146,1084 1143,1087 1140,1085 1138,1081 1135,1080 1135,1077'),(0,'1188,1132 1193,1134 1196,1133 1198,1136 1198,1139 1195,1140 1192,1139 1191,1143 1188,1144 1184,1142 1182,1138 1183,1134'),(0,'1177,1151 1180,1154 1179,1158 1177,1162 1174,1161 1173,1154 1174,1152')]),
('south','Southern area','wall-t9d03c',[],(1056,1360),[]),
]
ruin=['929,1443 954,1443 954,1418','1004,1443 973,1443 973,1415','988,1459 982,1459 982,1523','925,1527 925,1555 931,1555']
out='';n=f=0
for a,name,o,holes,(cx,cy),rocks in A:
    ring=simp(T[o]);hs=[(h,simp(T[h])) for h in holes]
    for i,p in rocks:
        if not i: n+=1;i=f'wall-{n}'
        hs.append((i,P(p) if p else simp(T[i],.8)))
    g=orient(Polygon(ring,[h for _,h in hs]));assert g.is_valid,a
    rs=[g.exterior]+list(g.interiors);assert len(g.interiors)==len(hs)
    f+=1
    out+=f'<g id="{a}" data-name="{name}">\n'
    out+=f'<path id="floor-{f}" class="rm-f-floor_field" data-layer="floor-L0" d="'+' '.join(d([(int(x),int(y)) for x,y in r.coords[:-1]]) for r in rs)+'"/>\n'
    f+=1
    out+=f'<rect id="floor-{f}" class="rm-f-floor_built" data-layer="floor-L0" x="{cx-8}" y="{cy-8}" width="16" height="16"/>\n'
    for i,h in [(o,ring)]+hs: out+=f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(h)}"/>\n'
    for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):
        n+=1;out+=f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d([(cx+sx*8,cy+sy*8),(cx+sx*4,cy+sy*4)],False)}"/>\n'
    if a=='south':
        for r in ruin: n+=1;out+=f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d(P(r),False)}"/>\n'
    out+='</g>\n'
b=open('drawing.svg').read();open('out/drawing.svg','w').write(b.replace('</svg>',out+'</svg>'))
