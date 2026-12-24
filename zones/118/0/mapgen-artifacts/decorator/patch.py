s=open('scratch/build.py').read()
s=s.replace("M1488,1138 L1484,1151 L1479,1163 L1476,1174 L1483,1171 L1489,1175 L1494,1171 L1500,1174 L1496,1161 L1492,1151Z\"/>')",
"M1487,1140 L1483,1150 L1482,1160 L1475,1175 L1488,1177 L1501,1175 L1495,1161 L1491,1149Z\"/>')\nadd('east-coast','<path id=\"landmark.lighthouse.ridge\" data-layer=\"landmarks\" class=\"rm-s-detail\" d=\"M1488,1150 L1489,1159 L1486,1167\"/>')")
# closed small walls as rocks too
s=s.replace("n=0\nfor r in rings:","""n=0
seen=[Polygon(r) for r in rings]
for m in re.finditer(r'<path id="(wall|ledge)[^"]*" class="rm-s-wall"[^>]* d="([^"]+)"',D):
    q=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\\d.]+,-?[\\d.]+',m.group(2))]
    if len(q)>3 and (q[0]==q[-1] or 'Z' in m.group(2)) and Polygon(q).area<400 and not any(o.area<400 and o.distance(Polygon(q))<2 for o in seen): rings.append(q);seen.append(Polygon(q))
for r in rings:""")
s=s.replace("Polygon([(ax,ay),(ax-55*s,ay+69*s),(ax+55*s,ay+64*s)])","mf(ax,ay,s)")
s=s.replace("M=[(958,747,1.0,0,'north-hills'),(905,937,.9,0,'middle-mountains')]","""def mf(ax,ay,s): return Polygon([(ax+(x-58)*s,ay+(y-7)*s) for x,y in((58,7),(92,23),(117,76),(3,76),(24,35))])
def hf(ax,ay,s,m):
    k=-1 if m else 1
    return Polygon([(ax,ay),(ax-14*k*s,ay+29.5*s),(ax+16*k*s,ay+26.5*s)])
cand=sorted(((dx,dy) for dx in range(-30,31) for dy in range(-30,31)),key=lambda q:q[0]**2+q[1]**2)
placed=[]
def fit(f,s):
    def ok(p): return any(p.buffer(3.5).within(h) for h in hill) and all(p.distance(q)>=2.5 for q in placed)
    for dx,dy in cand:
        for sc in s:
            p=f(dx,dy,sc)
            if ok(p): placed.append(p);return dx,dy,sc
M=[]
for ax,ay,s,a in((958,747,1,'north-hills'),(905,937,.95,'middle-mountains')):
    r=fit(lambda dx,dy,sc:mf(ax+dx,ay+dy,sc),(s,.95,.9))
    print('mtn',ax,ay,r)
    if r: M.append((ax+r[0],ay+r[1],r[2],0,a))
H2=[]
for ax,ay,s,m in H[:-1]:
    r=fit(lambda dx,dy,sc:hf(ax+dx,ay+dy,sc,m),(s,.9))
    print('hill',ax,ay,r)
    if r: H2.append((ax+r[0],ay+r[1],r[2],m))
H=H2+H[-1:]""")
open('scratch/build.py','w').write(s)
