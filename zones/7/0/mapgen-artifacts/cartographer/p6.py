s=open('scratch/r1.py').read()
s=s.replace("rm('ledge-66')","rm('ledge-66');rm('ledge-tc0a6e')")
s=s.replace("if '--write'","""RK=unary_union([Polygon(c) for v in holes.values() for c in v])
new['clipped']=[]
for i,l,lay in els:
    if lay!='slopes' or l.distance(RK)>=2.3: continue
    ps=sorted(lines(l.difference(RK.buffer(3.2))),key=lambda z:-z.length)
    b=ps[0] if ps else None
    print('clip',i,round(l.length),[round(z.length) for z in ps])
    if b is None or b.length<13: continue
    setd(i,'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in b.coords));new['clipped'].append(i)
if '--write'""",1)
open('scratch/r1.py','w').write(s)
