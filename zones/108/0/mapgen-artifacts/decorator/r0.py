import re
s=open('out/decor.svg').read()
for n,dy in ((8,8),(9,6),(11,5)):
    for i in (f'mill-{n}',f'mill-{n}-sails'):
        s,k=re.subn(rf'(<path id="{i}"[^>]* d=")([^"]+)',lambda m:m[1]+re.sub(r',(\d+)',lambda q:f',{int(q[1])+dy}',m[2]),s)
        assert k==1
open('out/decor.svg','w').write(s)
