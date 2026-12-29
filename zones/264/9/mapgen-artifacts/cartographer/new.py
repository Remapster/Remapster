s=open('scratch/draw.py').read()
a=s.index('for c in (W1');b=s.index('w1,w2,w3,w4,i4,i5=chains')
s=s[:a]+'''mid=lambda p,q:((p[0]+q[0])//2,(p[1]+q[1])//2)
for c in (W1,W2,W3,W4,I4,I5):
    segs=[[i,g,P(t)] for i,g,t in c]
    ring=c is I4 or c is I5
    if ring:
        m=mid(segs[0][2][0],segs[0][2][1])
        segs[0][2][0]=m; segs[-1][2].append(m)
    # joints in the middle of an edge, so that compose rounds every corner
    for x,y in zip(segs,segs[1:]):
        m=mid(x[2][-1],y[2][0]); x[2].append(m); y[2].insert(0,m)
    full=[]
    for i,g,p in segs:
        q=[p[0]]
        for t in p[1:]:
            if t!=q[-1]: q.append(t)
        full+=q if not full else q[1:]
        if i=='auto': n+=1;i='wall-%d'%n
        out[g].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{D(q)}"/>')
    chains.append(full)
'''+s[b:]
open('scratch/draw.py','w').write(s)
