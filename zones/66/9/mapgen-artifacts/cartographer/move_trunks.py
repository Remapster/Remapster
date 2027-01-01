import re
p='out/drawing.svg'; t=open(p).read()
for i,dx,dy in [('wall-9',-11,20),('wall-10',0,18),('wall-11',9,4),('wall-14',0,17)]:
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,t)[1]
    n=re.sub(r'(\d+),(\d+)',lambda m:f'{int(m[1])+dx},{int(m[2])+dy}',d)
    c=t.count(d); assert c==2,(i,c)   # its own line and the opening in floor-1
    t=t.replace(d,n); print(i,d,'->',n)
open(p,'w').write(t)
