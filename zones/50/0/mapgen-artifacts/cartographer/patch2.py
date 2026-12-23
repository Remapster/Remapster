p='scratch/build.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# F006: west ends open
r("a([(984,892),(984,900),(949,900),(949,917),(992,917)])","a([(984,892),(984,900),(949,900)]); a([(949,917),(992,917)])")
# blind niches: two sides, closed by the bow
r("hid(g,F([(822,755),(822,742),(842,742),(842,755)]))","hid(g,F([(822,755),(822,736)])); hid(g,F([(842,755),(842,736)]))")
r("hid(g,[(822,1421),(822,1434),(842,1434),(842,1421)])","hid(g,[(822,1421),(822,1440)]);hid(g,[(842,1421),(842,1440)])")
r("hid(g,[(1165,822),(1178,822),(1178,842),(1165,842)])","hid(g,[(1165,822),(1184,822)]);hid(g,[(1165,842),(1184,842)])")
r("# a gate's edges are lines of their own","""# F007: the game map's arch tops: the outer edge bows 4 px in at each gate. (x, y, inward dx, dy, blind)
BOW=[(1088,992,0,1,1),(1088,1184,0,-1,1),(992,1088,1,0,0),(1184,1088,-1,0,0),
 (832,736,0,1,1),(736,832,1,0,1),(928,832,-1,0,0),(832,928,0,-1,0),
 (992,832,1,0,0),(1184,832,-1,0,1),(1088,928,0,-1,1),
 (832,1248,0,1,0),(736,1344,1,0,0),(928,1344,-1,0,0),(832,1440,0,-1,1),
 (1088,1248,0,1,1),(992,1344,1,0,0),(1184,1344,-1,0,0),
 (1344,1248,0,1,0),(1248,1344,1,0,0),(1440,1344,-1,0,0),(1344,1440,0,-1,0),
 (832,992,0,1,0),(928,1088,-1,0,0),(832,1184,0,-1,0),(1248,1088,1,0,0),(1344,1184,0,-1,0)]
bowed=set()
mv={}
for x,y,dx,dy,b in BOW:
    for t in(-10,10):
        q=(x+t*abs(dy),y+t*abs(dx)); mv[q]=(q[0]+4*dx,q[1]+4*dy)
def bow(pts,only=None):
    out=[tuple(pts[0])]
    for p,q in zip(pts,pts[1:]):
        k=0 if p[1]==q[1] else 1; ins=[]
        for i,(x,y,dx,dy,b) in enumerate(BOW):
            if only and not b: continue
            if p[0]!=q[0] and p[1]!=q[1]: continue
            if k!=(0 if dy else 1): continue
            c=(x,y)
            if p[1-k]!=c[1-k] or not min(p[k],q[k])<=c[k]-14<c[k]+14<=max(p[k],q[k]): continue
            u=(1,0) if k==0 else (0,1)
            z=[(x+t*u[0]+e*dx,y+t*u[1]+e*dy) for t,e in((-14,0),(-10,4),(10,4),(14,0))]
            if q[k]<p[k]: z=z[::-1]
            ins.append((abs(c[k]-p[k]),z))
            if not only: bowed.add(i)
        for _,z in sorted(ins): out+=z
        out.append(tuple(q))
    return out
for g in G:
    for j,e in enumerate(G[g]):
        if isinstance(e,str):
            # the floor stops at a bow with no way through
            if 'data-layer="floor-L0"' in e:
                def f(m):
                    q=[tuple(map(int,v.split(','))) for v in re.findall(r'\\d+,\\d+',m.group(1))]
                    if q[0]==q[-1]: q=q[:-1]
                    b0=(min(x for x,y in q),min(y for x,y in q),max(x for x,y in q),max(y for x,y in q))
                    if b0[2]-b0[0]<120 or b0[3]-b0[1]<120: return m.group(0)
                    return d(bow(q+[q[0]],1)[:-1],1)
                G[g][j]=re.sub(r'(M[^Z]*Z)',f,e)
            continue
        if e[2]=='walls': e[1]=bow(e[1])
        e[1]=[mv.get(tuple(q),q) if i in(0,len(e[1])-1) else q for i,q in enumerate(e[1])]
floors2[:]=[(g,[[mv.get(tuple(q),tuple(q)) for q in p[0]]]) for g,p in floors2]
assert len(bowed)==len(BOW),set(range(len(BOW)))-bowed
# a gate's edges are lines of their own""")
# the bars go in after they are moved
a=s.index("for g,p in floors2:\n    n['floor']+=1"); b=s.index("# F007: the game map's"); c=s.index("# a gate's edges are lines of")
s=s[:a]+s[b:c]+s[a:b]+s[c:]
open(p,'w').write(s)
