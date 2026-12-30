import re
p='out/drawing.svg'; s=open(p).read()
def rep(i,a,b):
    global s
    m=re.search(r'<path id="%s"[^>]*>'%i,s); t=m[0]; assert t.count(a)==1,(i,a)
    s=s.replace(t,t.replace(a,b))
rep('floor-54','M1424,758 L1475,707 L1465,697','M1431,751 L1475,707 L1465,697')
rep('floor-54','L1395,714 L1431,751"','L1395,714 Z"')
for i in('floor-52','ledge-t66308'): rep(i,'1475,708','1475,707')
for i in('floor-35','wall-te7b0c'): rep(i,'1424,759','1424,758')
a='<path id="ledge-t66308"'
s=s.replace(a,'<path id="wall-45" class="rm-s-wall_built" data-layer="walls" d="M1424,758 L1431,751"/>\n'+a)
assert s.count('id="wall-45"')==1
open(p,'w').write(s)
