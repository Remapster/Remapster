import re
s=open('out/decor.svg').read()
P={1:[(0,34),(6,39),(0,50),(-6,39)],2:[(-30,-18),(-37,-14),(-43,-25),(-31,-25)],3:[(30,-18),(37,-14),(43,-25),(31,-25)]}
for w,x in (('west',864),('east',1184)):
    for n,p in P.items():
        t=' '.join(f'{x+a},{1484+b}' for a,b in p)
        s,k=re.subn(rf'(id="ring-{w}-point-{n}"[^>]*points=")[^"]*',lambda m:m[1]+t,s); assert k==1
open('out/decor.svg','w').write(s)
