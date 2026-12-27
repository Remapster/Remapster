import json,re
d=json.load(open('scratch/o.json'))['floors'][0]['d']
rings=[[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',s)] for s in d.split('Z') if s.strip()]
def insert(p):  # put p on the nearest wall segment, or move a corner within 2 px to it
    best=None
    for r in rings:
        for i,a in enumerate(r):
            b=r[(i+1)%len(r)]
            dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/((dx*dx+dy*dy) or 1)))
            e=((a[0]+t*dx-p[0])**2+(a[1]+t*dy-p[1])**2)**.5
            if best is None or e<best[0]: best=(e,r,i)
    e,r,i=best
    print('join',p,'was',round(e,1),'px off the wall')
    for j in (i,(i+1)%len(r)):
        if (r[j][0]-p[0])**2+(r[j][1]-p[1])**2<=5: r[j]=p; return
    r.insert(i+1,p)
ledges={'ledge-west':[(980,941),(983,935),(992,925),(997,922),(1003,920)],
 'ledge-east':[(1106,917),(1114,919),(1120,924),(1125,931),(1127,939)],
 'ledge-north-chamber':[(1197,683),(1193,677),(1192,670)],
 'ledge-east-chamber':[(1106,1067),(1111,1062),(1112,1054)],
 'ledge-south-chamber':[(979,1237),(983,1242),(984,1250)]}
for k,l in ledges.items():
    insert(l[0])
    if k in('ledge-west','ledge-east'): insert(l[-1])
def cross(axis,c,near):  # wall positions across the way at a door
    out=[]
    for r in rings:
        for i,a in enumerate(r):
            b=r[(i+1)%len(r)]; u,v=(0,1) if axis=='x' else (1,0)
            if (a[u]-c)*(b[u]-c)<=0 and a[u]!=b[u]: out.append(a[v]+(b[v]-a[v])*(c-a[u])/(b[u]-a[u]))
    lo=max(o for o in out if o<near); hi=min(o for o in out if o>near); return round(lo),round(hi)
doors={'_1t0':(1184,704,'h'),'_1t7':(1152,864,'v'),'_1t8':(1024,864,'v'),'_1t9':(1056,1024,'h'),'_1ta':(992,1216,'h'),'_1tb':(896,1312,'v'),'_1tc':(832,1312,'v')}
st=[]
for k,(x,y,o) in doors.items():
    if o=='h': lo,hi=cross('y',y,x); s=[((lo,y),(x-4,y)),((hi,y),(x+4,y))]
    else: lo,hi=cross('x',x,y); s=[((x,lo),(x,y-4)),((x,hi),(x,y+4))]
    for q in s: insert(q[0])
    print(k,lo,hi); st+=[(f'wall-door{k}-{n}',*q) for n,q in zip('ab',s)]
short={'wall-door_1t8-a':(0,1),'wall-door_1tb-b':(0,-1)}
st=[(k,a,(b[0]+short.get(k,(0,0))[0],b[1]+short.get(k,(0,0))[1])) for k,a,b in st]
P=lambda r,z='':'M'+' L'.join(f'{x},{y}' for x,y in r)+z
o=rings[0]; ends=[i for i,p in enumerate(o) if p[0]<=1153 and 725<p[1]<746]
print('mouth',[o[i] for i in ends]); i,j=ends
assert j==i+1
E=['<g id="caves" data-name="Caves">']
E.append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(P(r," Z") for r in rings)}"/>')
E.append(f'<path id="wall-outer" class="rm-s-wall" data-layer="walls" d="{P(o[j:]+o[:j])}"/>')
for n,r in enumerate(rings[1:],1): E.append(f'<path id="wall-rock-{n}" class="rm-s-wall" data-layer="walls" d="{P(r," Z")}"/>')
for k,l in ledges.items(): E.append(f'<path id="{k}" class="rm-s-wall" data-layer="walls" d="{P(l)}"/>')
for k,a,b in st: E.append(f'<path id="{k}" class="rm-s-wall_built" data-layer="walls" d="{P([a,b])}"/>')
E.append('</g>')
t=open('drawing.svg').read(); open('out/drawing.svg','w').write(t.replace('</svg>','\n'.join(E)+'\n</svg>'))
print([len(r) for r in rings])
# ids in mapgen's form
t=open('out/drawing.svg').read(); nw=nl=0
def ren(m):
    global nw,nl
    if m[1]=='wall': nw+=1; new=f'wall-{nw}'
    else: nl+=1; new=f'ledge-{nl}'
    print(new,'=',m[0][4:-1]); return f'id="{new}"'
t=re.sub(r'id="(wall|ledge)-[^"]*"',ren,t); open('out/drawing.svg','w').write(t)
