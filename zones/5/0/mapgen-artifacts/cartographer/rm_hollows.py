import re
p='out/drawing.svg'; s=open(p,newline='').read(); n0=len(s)
ids=['wall-%d'%i for i in range(25,33)]
pts=lambda d: frozenset(re.findall(r'-?\d+,-?\d+',d))
rings=set()
for i in ids:
    m=re.search(r'<path id="%s"[^>]* d="([^"]*)"/>\r?\n'%i,s); assert m and 'data-pit' in m[0]
    rings.add(pts(m[1])); s=s.replace(m[0],'')
hit=0
for f in ('floor-5','floor-6'):
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)(")'%f,s)
    subs=re.findall(r'M[^M]*',m[2])
    keep=[x for x in subs if pts(x) not in rings]; hit+=len(subs)-len(keep)
    print(f,len(subs),'->',len(keep))
    s=s.replace(m[0],m[1]+''.join(keep).strip()+m[3])
assert hit==8,hit
open(p,'w',newline='').write(s)
