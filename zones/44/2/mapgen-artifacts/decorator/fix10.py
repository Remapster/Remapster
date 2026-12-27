p='scratch/build2.py';s=open(p).read()
a=s.index("for i,c in enumerate(['building'"); b=s.index("ST={'mountain'")
s=s[:a]+'''def trim(q,k0,k1):
    # shorten a line at both ends, so that round caps do not overlap
    q=[tuple(map(float,x.split(','))) for x in q]
    def m(u,v,k):
        d=((v[0]-u[0])**2+(v[1]-u[1])**2)**.5; return (u[0]+(v[0]-u[0])*k/d,u[1]+(v[1]-u[1])*k/d)
    q[0],q[-1]=m(q[0],q[1],k0),m(q[-1],q[-2],k1)
    return ['%.1f,%.1f'%x for x in q]
for k,c,i,j,k0,k1 in (('','building',0,2,0,1.2),('.2','water_edge',1,3,1,1),('.3','slope',2,5,1,0)):
    for n,a,b in (('west-channel',WN,WS),('north-mouth',NW,NE)):
        add('coast',f'<path id="coast.{n}{k}" class="rm-s-{c}" data-layer="decorations" d="{line(trim(a[i:j],k0,k1),trim(b[i:j],k0,k1))}"/>')
'''+s[b:]
open(p,'w').write(s)
