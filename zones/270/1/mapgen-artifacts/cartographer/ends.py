import re,math
from lxml import etree
L={}
for p in etree.parse('walls.svg').iter('{*}path'):
    d=p.get('d'); pts=[tuple(map(float,x.split(','))) for x in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
    L[p.get('id')]=(pts,'Z' in d.upper())
print('closed',[k for k,v in L.items() if v[1] or v[0][0]==v[0][-1]])
E=[(k,w,(v[0][0] if w=='s' else v[0][-1])) for k,v in L.items() if not v[1] and v[0][0]!=v[0][-1] for w in 'se']
for k,w,p in E:
    o=sorted((round(math.dist(p,q)),kk,ww,q) for kk,ww,q in E if (kk,ww)!=(k,w))[:3]
    print(k,w,p,' | '.join(f'{a} {b[5:]}{c} {q[0]:.0f},{q[1]:.0f}' for a,b,c,q in o))
