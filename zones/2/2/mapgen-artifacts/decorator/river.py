"""Rebuild water.river from the shores in drawing.svg."""
import re
s=open('drawing.svg').read()
def w(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1)
    return re.findall(r'(-?[\d.]+,-?[\d.]+)',d)
p=[]
for i in ['wall-5','wall-t81498','wall-3','wall-t653f3','wall-t6fb37','wall-tbeb37']: 
    for q in w(i):
        if not p or p[-1]!=q: p.append(q)
p+=w('wall-tb2429')[::-1]
d='M'+' L'.join(p)+' Z'
o=open('out/decor.svg').read()
n,c=re.subn(r'(<path id="water.river"[^>]* d=")[^"]+',lambda m:m.group(1)+d,o); assert c==1
open('out/decor.svg','w').write(n); print(d)
