# North half by hand; the south half is it turned 180 degrees about (1024,1088).
import re
def ch(axis, edge, s, vert=False):
    """side chamber: axis = its place along the corridor, edge = the corridor's wall, s = -1/+1 the side"""
    p=[(-6,0),(-6,6),(-18,18),(-18,30),(-6,42),(6,42),(18,30),(18,18),(6,6),(6,0)]
    return [((edge+s*b,axis+a) if vert else (axis+a,edge+s*b)) for a,b in p]
def L(pts): return ' L'.join(f'{x},{y}' for x,y in pts)
def xs(edge,s,row): return [q for x in row for q in ch(x,edge,s)]
R4=(928,992,1056,1120); R2=(928,992)
W='walls'; B='rm-s-wall_built'; F='rm-f-floor_built'
nn=[(874,762),(880,762),(880,754)]+xs(754,-1,R4)+[(1162,754)]
ns=[(874,774),(880,774),(880,782),(1162,782)]
ew=[(1202,822),(1202,957),(1210,957),(1210,962)]
ee=[(1230,822)]+ch(864,1230,1,True)+ch(928,1230,1,True)+[(1230,957),(1222,957),(1222,962)]
bi=[(838,830),(838,835),(846,835),(846,870),(858,882)]+xs(882,-1,R2)+[(1034,882)]
bo=[(826,830),(826,835),(818,835),(818,877),(851,910),(934,910),(946,922),(946,998),(934,1010),(886,1010)]
jr=[(1034,910),(986,910),(974,922),(974,998),(986,1010),(1168,1010),(1168,1018),(1174,1018)]
cs=[(886,1038)]+xs(1038,1,R4)+[(1168,1038),(1168,1030),(1174,1030)]
O='A42,63 0 0 '; C='A56,56 0 '
def Q(cx,cy,quad,p,q):
    """a corner of an oval hall, from p to q: straight side, curve, flat end"""
    sx=1 if 'E' in quad else -1; sy=1 if 'S' in quad else -1
    side=(cx+sx*42,cy+sy*16); cap=(cx+sx*8,cy+sy*62); c1=(cx+sx*42,cy+sy*36); c2=(cx+sx*26,cy+sy*62)
    f=lambda t:f'{t[0]},{t[1]}'
    if p[0]==side[0]: return f'L{f(side)} C{f(c1)} {f(c2)} {f(cap)} L{f(q)}'
    return f'L{f(cap)} C{f(c2)} {f(c1)} {f(side)} L{f(q)}'
areas=[ # slug, name, floors(level,d), walls(kind,d)
('corridors','Corridors',[(0,'M'+L(nn+ns[::-1])+' Z'),(0,'M'+L(ee+ew[::-1])+' Z'),
   (0,'M'+L(bi+jr+cs[::-1]+bo[::-1])+' Z')],
  [('wall','M'+L(p)) for p in (nn,ns,ew,ee,bi,bo,jr,cs)]),
('oval-hall-a','Oval hall with doors to a corridor and a bend',
  [(1,f'M874,762 {Q(832,768,"NE",(874,762),(832,706))} {Q(832,768,"NW",(832,706),(790,759))} L784,759 L784,777 L790,777 {Q(832,768,"SW",(790,777),(826,830))} L838,830 {Q(832,768,"SE",(838,830),(874,774))} Z')],
  [('wall',f'M874,762 {Q(832,768,"NE",(874,762),(832,706))} {Q(832,768,"NW",(832,706),(790,759))} L784,759 L784,777 L790,777 {Q(832,768,"SW",(790,777),(826,830))}'),('wall',f'M838,830 {Q(832,768,"SE",(838,830),(874,774))}')]),
('oval-hall-b','Oval hall between two corridors',
  [(1,f'M1222,962 {Q(1216,1024,"NE",(1222,962),(1258,1015))} L1264,1015 L1264,1033 L1258,1033 {Q(1216,1024,"SE",(1258,1033),(1216,1086))} {Q(1216,1024,"SW",(1216,1086),(1174,1030))} L1174,1018 {Q(1216,1024,"NW",(1174,1018),(1210,962))} Z')],
  [('wall',f'M1222,962 {Q(1216,1024,"NE",(1222,962),(1258,1015))} L1264,1015 L1264,1033 L1258,1033 {Q(1216,1024,"SE",(1258,1033),(1216,1086))} {Q(1216,1024,"SW",(1216,1086),(1174,1030))}'),('wall',f'M1174,1018 {Q(1216,1024,"NW",(1174,1018),(1210,962))}')]),
('round-hall-stone','Round hall with the standing stone',
  [(0,f'M1162,754 A56,56 0 0 1 1216,712 A56,56 0 0 1 1272,768 A56,56 0 0 1 1230,822 L1202,822 A56,56 0 0 1 1162,782 Z')],
  [('wall',f'M1162,754 A56,56 0 0 1 1216,712 A56,56 0 0 1 1272,768 A56,56 0 0 1 1230,822'),('wall',f'M1202,822 A56,56 0 0 1 1162,782')]),
('round-hall-dais-a','Round hall with a dais, at the bend',[(0,f'M1034,910 A56,56 0 0 0 1088,952 A56,56 0 0 0 1144,896 A56,56 0 0 0 1088,840 A56,56 0 0 0 1034,882 Z')],
  [('wall',f'M1034,910 A56,56 0 0 0 1088,952 A56,56 0 0 0 1144,896 A56,56 0 0 0 1088,840 A56,56 0 0 0 1034,882'),('ledge','M1062,889 L1075,889 A17,17 0 1 1 1075,903 L1062,903')]),
('round-hall-dais-b','Round hall with a dais, at the long corridor',[(0,f'M886,1038 A56,56 0 0 1 832,1080 A56,56 0 0 1 776,1024 A56,56 0 0 1 832,968 A56,56 0 0 1 886,1010 Z')],
  [('wall',f'M886,1038 A56,56 0 0 1 832,1080 A56,56 0 0 1 776,1024 A56,56 0 0 1 832,968 A56,56 0 0 1 886,1010'),('ledge','M858,1017 L845,1017 A17,17 0 1 0 845,1031 L858,1031')]),
]
def turn(d):  # 180 degrees keeps the radii, flags and sweep
    return ' '.join(re.sub(r'(\d+),(\d+)$',lambda m:f'{2048-int(m[1])},{2176-int(m[2])}',t) if not t.startswith('A') else t for t in d.split(' '))
n={'wall':0,'ledge':0,'floor':0}; out=[]
for half in ('north','south'):
    for slug,name,fl,wl in areas:
        out.append(f'<g id="{half}-{slug}" data-name="{name}, {half}">')
        for lv,d in fl:
            n['floor']+=1; d=turn(d) if half=='south' else d
            out.append(f'<path id="floor-{n["floor"]}" class="{F}" data-layer="floor-L{lv}" d="{d}"/>')
        for k,d in wl:
            n[k]+=1; d=turn(d) if half=='south' else d
            out.append(f'<path id="{k}-{n[k]}" class="{B}" data-layer="walls" d="{d}"/>')
        out.append('</g>')
s=open('drawing.svg').read()
if '</defs>' in s: s=s[:s.index('</defs>')+7]+'\n</svg>\n'
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
