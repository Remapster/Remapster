import sys; sys.path.insert(0,'scratch')
from mkways import *
from shapely import wkt
src=open('scratch/write.py').read(); i=src.index('def dstr'); exec(src[i:src.index('lines=wkt')])
s=open('out/decor.svg').read()
faces=wkt.loads(open('scratch/faces.wkt').read())
for n,fk,o in (('ways-west','floor-100',W0),('ways-east','floor-200',E0)):
    g=make(fk)
    if 'east' in n: g=g.difference(faces)
    d=g.symmetric_difference(make_valid(o)).buffer(-.1).buffer(.1)
    print(n,'changed',[( [round(x) for x in p.bounds],round(p.area,1)) for p in getattr(d,'geoms',[d]) if p.area>.5])
    if 'east' in n: s=re.sub(r'(<path id="%s"[^>]* d=")[^"]*'%n,lambda m:m[1]+dstr(g),s)
open('out/decor.svg','w').write(s)
