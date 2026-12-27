import re,json,math
W=open('walls.svg').read()
P={m[1]:[tuple(map(int,a.split(','))) for a in re.findall(r'-?\d+,-?\d+',m[2])] for m in re.finditer(r'id="(wall-t\w+)"[^>]*? d="([^"]*)"',W)}
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L)) if L else 0
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def rdp(p,t):
    if len(p)<3: return p
    i,d=max(((i,dist(p[i],p[0],p[-1])) for i in range(1,len(p)-1)),key=lambda x:x[1])
    return [p[0],p[-1]] if d<=t else rdp(p[:i+1],t)[:-1]+rdp(p[i:],t)
def ring(p,t):  # closed, without repeated end
    j=max(range(len(p)),key=lambda i:math.dist(p[0],p[i]))
    return rdp(p[:j+1],t)[:-1]+rdp(p[j:]+[p[0]],t)[:-1]
def area(p): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))/2
def d(p,z=True): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
T=1.8
NUDGE={(927,549):(925,551),(920,544):(918,546),(934,545):(936,543),(1058,1308):(1060,1306),(1064,1312):(1066,1310),(1049,1310):(1047,1311),(1241,1374):(1239,1376),(1250,1372):(1252,1370),(1256,1376):(1258,1374)}
used=set()
def nud(p):
    used.update(set(p)&set(NUDGE)); return [NUDGE.get(a,a) for a in p]
isl=[('northwest-island','Northwest Island','wall-t05027',[]),
 ('north-island','North Island','wall-tc3e02',['wall-tbdc5a','wall-tba28e']),
 ('west-island','West Island','wall-ta6c2d',['wall-t20c75']),
 ('southwest-island','Southwest Island','wall-t7e901',['wall-t91aa2','wall-t6bf9d']),
 ('southeast-island','Southeast Island','wall-tfe259',['wall-tecaa6'])]
gates={'north-island':(1440,736),'southwest-island':(608,1312),'southeast-island':(1504,1376)}
out=[];n=0
def wall(id,p,z=True,cls='rm-s-wall',x=''): return f'<path id="{id}" class="{cls}" data-layer="walls"{x} d="{d(p,z)}"/>'
def crossings(p,x):
    ys=[]
    for a,b in zip(p,p[1:]+p[:1]):
        if (a[0]<=x)!=(b[0]<=x): ys.append(a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0]))
    return ys
for gid,name,main,holes in isl:
    g=[]; ctx=''
    if gid=='north-island':
        q=P[main]; i=q.index((1171,737)); j=q.index((1196,730))
        # way to the Spire: open wall at y 736, the rest is context
        body=q[j:]+q[:i]           # 1196,730 ... round ... 1170,729
        body=[(1197,736)]+body+[(1171,736)]
        s=rdp(body[:len(body)//2+1],T)[:-1]+rdp(body[len(body)//2:],T)
        s=nud(s); w=wall(main,s,False); r=s
        ctx=f'<path id="floor-spire-way" class="rm-f-floor_field" data-layer="context" d="{d([(1171,736),(1178,767),(1172,778),(1172,800),(1196,800),(1196,790),(1191,782),(1194,771),(1189,758),(1197,736)])}"/>'
    else:
        r=nud(ring(P[main],T)); w=wall(main,r)
    s0=area(r); fl=[r]; hw=[]
    for h in holes:
        hr=nud(ring(P[h],T)); hw.append(wall(h,hr,x=' data-pit="1"'))
        fl.append(hr[::-1] if area(hr)*s0>0 else hr)
    g.append(f'<path id="floor-{gid}" class="rm-f-floor_field" data-layer="floor-L0" d="{" ".join(d(x) for x in fl)}"/>')
    if ctx: g.append(ctx)
    g.append(w); g+=hw
    if gid in gates:
        x,y=gates[gid]; ys=crossings(r,x)
        up=round(max(v for v in ys if v<y)); dn=round(min(v for v in ys if v>y)); print(gid,'gate',up,dn)
        for k,(a,b) in enumerate([(up,y-6),(y+6,dn)]):
            g.append(wall(f'wall-gate-{gid[:-7]}-{k+1}',[(x,a),(x,b)],False,'rm-s-wall_built'))
    print(gid,len(P[main]),'->',len(r))
    out.append(f'<g id="{gid}" data-name="{name}">\n'+'\n'.join(g)+'\n</g>')
ruin=[[(606,928),(618,928)],[(618,877),(618,914)],[(618,923),(618,954)],[(646,906),(705,906)],[(646,893),(646,906)],[(705,893),(705,906)],[(646,960),(646,931)],[(646,931),(688,931)]]
out.append('<g id="ruin" data-name="Ruin">\n'+'\n'.join(wall(f'wall-ruin-{i+1}',p,False,'rm-s-wall_built') for i,p in enumerate(ruin))+'\n</g>')
base=open('drawing.svg').read()
t='\n'.join(out)
c={'floor':0,'wall':0}
def num(m):
    c[m[1]]+=1; return f'id="{m[1]}-{c[m[1]]}"'
t=re.sub(r'id="(floor|wall)-(?:(?:north|west|south|spire)[\w-]*|gate[\w-]*|ruin[\w-]*)"',num,t)
out=[t]
open('out/drawing.svg','w').write(base.replace('</svg>','\n'.join(out)+'\n</svg>'))

print('nudges unused',set(NUDGE)-used)
