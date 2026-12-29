import re
s=open('drawing.svg').read(); o=open('out/decor.svg').read()
P=lambda d:re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)
w=lambda i:P(re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1))
p=[]
for i in ['wall-5','wall-t81498','wall-3','wall-t653f3','wall-tbeb37']:
    for q in w(i):
        if not p or p[-1]!=q: p.append(q)
p+=w('wall-tb2429')[::-1]
r=P(re.search(r'id="water.river"[^>]* d="([^"]+)"',o).group(1))
print('equal',p==r,len(p),len(r),set(p)^set(r))
