import re
s=open('drawing.svg').read(); o=open('out/decor.svg').read()
P=lambda d:re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)
w=lambda i:P(re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1))
p=[]
for i in ['wall-5','wall-t81498','wall-3','wall-t653f3','wall-tbeb37']:
    q=w(i)
    if p: assert p[-1]==q[0],(i,p[-1],q[0])
    p+=q[1:] if p else q
p+=w('wall-tb2429')[::-1]
m=re.search(r'(id="water.river"[^>]* d=")([^"]+)',o); r=P(m.group(2))
print('gone',[a for a in r if a not in p]); print('new',[a for a in p if a not in r]); print(len(p))
open('out/decor.svg','w').write(o[:m.start(2)]+'M'+' L'.join(','.join(a) for a in p)+' Z'+o[m.end(2):])
