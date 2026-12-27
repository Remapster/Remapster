import math,re,subprocess
d=open('drawing.svg').read()
s=open('out/decor.svg').read()
# current tokens come with compose; keep the placed style block but add the stair line from style/tokens.css
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+open('style/tokens.css').read()+m[2],s,flags=re.S)
names={'wall-8':'rock-pillar-north','wall-9':'rock-pillar-west','wall-10':'rock-pillar-mid','wall-11':'rock-pillar-east','wall-td1cc6':'rock-low-north','wall-teba81':'rock-low-south'}
rocks=''
for w,n in names.items():
    # inner edge of the outline as compose draws it (map units x 4 = px)
    c=re.search(r'id="%s" class="rm-f-ink" d="([^"]+)"'%w,open('scratch/composed-outlines.svg').read())[1]
    subs=[[tuple(4*float(v) for v in a.split(',')) for a in re.findall(r'[-\d.]+,[-\d.]+',x)] for x in c.split('Z') if x.strip()]
    c=min(subs,key=lambda r:max(a for a,b in r)-min(a for a,b in r))
    cum=[0]
    for i in range(len(c)): cum.append(cum[-1]+math.dist(c[i],c[(i+1)%len(c)]))
    q=[]
    for k in range(12):
        s0=cum[-1]*k/12;i=max(j for j in range(len(c)) if cum[j]<=s0);f=(s0-cum[i])/((cum[i+1]-cum[i]) or 1)
        u,v=c[i],c[(i+1)%len(c)];q.append((u[0]+(v[0]-u[0])*f,u[1]+(v[1]-u[1])*f))
    cx=sum(a for a,b in q)/12;cy=sum(b for a,b in q)/12
    q=[(a+(a-cx)/math.hypot(a-cx,b-cy)*0.25,b+(b-cy)/math.hypot(a-cx,b-cy)*0.25) for a,b in q]
    cnt=len(q);p=f'M{q[0][0]:.1f},{q[0][1]:.1f}'
    for i in range(cnt):
        o,u,v,w=q[i-1],q[i],q[(i+1)%cnt],q[(i+2)%cnt]
        p+=' C'+' '.join(f'{x:.1f},{y:.1f}' for x,y in ((u[0]+(v[0]-o[0])/6,u[1]+(v[1]-o[1])/6),(v[0]-(w[0]-u[0])/6,v[1]-(w[1]-u[1])/6),v))
    p+=' Z'
    rocks+=f'<path id="{n}" data-layer="decorations" class="rm-f-rock" d="{p}"/>\n'
def st(i,j,x,y):
    return (f'<circle id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="6"/>\n'
            f'<circle id="{j}" data-layer="landmarks" class="rm-f-ink" cx="{x}" cy="{y}" r="2"/>\n')
stairs=''.join(f'<path id="stair-east-{k+1}" data-layer="stairs" class="rm-s-stair" d="M{x},986 L{x},998"/>\n' for k,x in enumerate(range(1222,1273,5)))
def grp(g,body):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n).*?(</g>)'%g,lambda m:m[1]+body+m[2],s,flags=re.S); assert n==1
grp('great-hall',rocks+st('statue-hall-plinth','statue-hall',930,1056))
grp('statue-room',st('statue-room-plinth','statue-room-figure',1056,1124))
grp('east-corridors',stairs)
open('out/decor.svg','w').write(s)
