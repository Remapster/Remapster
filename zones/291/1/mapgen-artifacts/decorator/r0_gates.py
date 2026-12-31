import re
p='out/decor.svg'; L=open(p).read().split('\n')
def gate(i,cx,by,w):
    k=w/51
    return f'<use id="{i}" href="#rm-gate-reisenjima" data-layer="landmarks" x="{cx-25*k:.2f}" y="{by-42*k:.2f}" width="{w}" height="{44*k:.2f}"/>'
new=[gate('gate-small-1',1391,1003,14),gate('gate-small-2',1391,1020,14),gate('gate-small-3',1391,1039,14)]
out=[]
for l in L:
    if re.match(r'<line id="torii-1"',l): out+=new
    if re.match(r'<line id="torii-\d+"',l): continue
    if l.startswith('<path id="torii"'): l=gate('gate-shrine',1392,1152,45)
    out.append(l)
open(p,'w').write('\n'.join(out))
