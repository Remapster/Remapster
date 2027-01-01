import re,sys
K=float(sys.argv[1]); p='out/decor.svg'; s=open(p).read()
gap={'.36':0}
s=re.sub(r'<use id="one-way\.stair-[^>]*/>\n','',s)
for name,Y in(('north',832),('south',1152)):
    t,b=Y-6,Y+6
    rows={1:(1336,None),2:(1340,(Y-3,Y+1)),3:(1344,(Y-4,Y+3)),4:(1354,(Y-2,Y+2)),5:(1358,None)}
    for n,(x,g) in rows.items():
        d=f'M{x} {t} L{x} {b}' if not g else f'M{x} {t} L{x} {g[0]} M{x} {g[1]} L{x} {b}'
        s,c=re.subn(rf'(id="stairs\.room-{name}-{n}"[^>]* d=")[^"]*',lambda m:m[1]+d,s); assert c==1
    a=Y+.3
    use=f'<use id="one-way.stair-{name}" data-layer="decorations" href="#rm-one-way" x="{1350-44*K:.2f}" y="{a-21*K:.2f}" width="{112*K:.2f}" height="{40*K:.2f}" transform="rotate(180 1350 {a})"/>\n'
    s,c=re.subn(rf'(id="stairs\.room-{name}-5"[^>]*/>\n)',lambda m:m[1]+use,s); assert c==1
open(p,'w').write(s)
