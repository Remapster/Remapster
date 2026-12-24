# r2: the round chambers and hall bays as arcs of radius 28; the basins' inner ends as arcs of radius 6
import re,math
F='out/drawing.svg'; s=open(F).read()
C=[(1024,576),(960,640),(1088,640),(768,704),(800,800),(704,1024),(1024,1024),(1152,896),
   (928,752),(880,800),(928,848),(1040,736),(1024,704),(896,768),(960,768),(896,832),(960,832),(1024,768)]
M=[((752,680),(744,688),(768,704)),((1040,680),(1048,688),(1024,704)),((1040,1048),(1048,1040),(1024,1024))]
pts=lambda d:[[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',r)] for r in d.split('M')[1:]]
def get(i): return re.search(rf'<path id="{i}"[^>]* d="([^"]*)"/>\n?',s)
W={m[1]:(pts(m[2])[0],'Z' in m[2]) for m in re.finditer(r'<path id="([^"]+)" class="rm-s-wall_built"[^>]* d="([^"]*)"/>',s)}
# whole chambers on one line instead of split at the area's edge
W['wall-te5674']=([(1116,645),(1116,634)]+W['wall-te5674'][0]+[(965,668)],False)
W['wall-t1ab36']=(W['wall-t1ab36'][0][:-2],False)
W['wall-tf498a']=(W['wall-tf498a'][0]+W['wall-34'][0],False)
gone=['wall-9','wall-33','wall-34']
for g in gone: del W[g]; s=s.replace(get(g)[0],'')
ends={p for q,z in W.values() if not z for p in (q[0],q[-1])}
on=lambda p,c:abs(math.dist(p,c)-28)<1
worst=0; seen=set()
def arc(run,c,split=True):
    global worst
    ang=0
    for a,b in zip(run,run[1:]):
        t=math.atan2(b[1]-c[1],b[0]-c[0])-math.atan2(a[1]-c[1],a[0]-c[0]); ang+=(t+math.pi)%(2*math.pi)-math.pi
    a,b=run[0],run[-1]; h=math.dist(a,b)/2; sw=int(ang>0); lg=int(abs(ang)>math.pi)
    k=math.sqrt(max(0,28**2-h*h)); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
    ux,uy=(b[0]-a[0])/2/h,(b[1]-a[1])/2/h; e=1 if sw!=lg else -1
    cc=(mx-uy*k*e,my+ux*k*e)
    if split and math.dist(cc,c)>.6:
        # go through the exact north, east, south and west points of the circle
        A=lambda p:math.atan2(p[1]-c[1],p[0]-c[0]); sg=1 if sw else -1
        t=lambda p:(sg*(A(p)-A(a)))%(2*math.pi)
        card=sorted((q for q in [(c[0]+28,c[1]),(c[0],c[1]+28),(c[0]-28,c[1]),(c[0],c[1]-28)] if .3<t(q)<abs(ang)-.3),key=t)
        if card:
            full=[a]+card+[b]; seg=[]
            for u,v in zip(full,full[1:]):
                n=[u]+[q for q in run if t(u)%(2*math.pi)+.01<t(q)<t(v)-.01]+[v]
                seg.append(arc(n,c,False))
            return ' '.join(seg)
    if math.dist(cc,c)>.9: print('centre off',round(math.dist(cc,c),2),c,a,b)
    worst=max(worst,math.dist(cc,c)); seen.add(frozenset((a,b)))
    return f'A28 28 0 {lg} {sw} {b[0]},{b[1]}'
def conv(p,closed):
    if closed:
        if p[0]==p[-1]: p=p[:-1]
        k=next(i for i,q in enumerate(p) if not any(on(q,c) for c in C)) if any(not any(on(q,c) for c in C) for q in p) else 0
        p=p[k:]+p[:k]+[p[k]]
    out=[f'M{p[0][0]},{p[0][1]}']; i=0
    while i<len(p)-1:
        a,b=p[i],p[i+1]
        mth=next((m for m in M if {a,b}=={m[0],m[1]}),None)
        if mth:
            c=mth[2]; cr=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
            out.append(f'A6 6 0 1 {0 if cr>0 else 1} {b[0]},{b[1]}'); i+=1; continue
        best=None
        for c in C:
            j=i
            while j<len(p)-1 and on(p[j],c) and on(p[j+1],c) and math.dist(p[j],p[j+1])<16 and (j==i or p[j] not in ends): j+=1
            if j>i and (not best or j>best[0]): best=(j,c)
        if best: out.append(arc(p[i:best[0]+1],best[1])); i=best[0]
        else:
            i+=1
            if not(closed and i==len(p)-1): out.append(f'L{b[0]},{b[1]}')
    return ' '.join(out)+(' Z' if closed else '')
for i,(p,z) in W.items():
    m=get(i); s=s.replace(m[0],m[0].replace(m[1],conv(p,z)))
wa=set(seen); seen.clear()
m=get('floor-1'); s=s.replace(m[1],' '.join(conv(r,True) for r in pts(m[1])))
print('worst centre',round(worst,2),'wall arcs',len(wa),'floor arcs',len(seen),'only one of them',[tuple(x) for x in wa^seen])
open(F,'w').write(s)
