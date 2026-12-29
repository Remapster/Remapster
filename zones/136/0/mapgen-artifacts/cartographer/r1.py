import re
p='out/drawing.svg';s=open(p).read()
def d(i): return re.search(rf'<path id="{i}"[^>]* d="([^"]*)"/>\n?',s)
for a,b in (('wall-40','wall-43'),('wall-47','wall-49')):
    A=d(a).group(1);m=d(b);B=m.group(1)
    assert A.split()[-1].lstrip('L')==B.split()[0].lstrip('M')
    s=s.replace(m.group(0),'');s=s.replace(f'd="{A}"',f'd="{A} '+' '.join(B.split()[1:])+'"')
H=[(907,1157),(1061,939),(977,1230)]
O=[(-1,-3),(1,-3),(3,-1),(3,1),(1,3),(-1,3),(-3,1),(-3,-1)]
w='';f=d('floor-1').group(1)
nf=f
for k,(x,y) in enumerate(H):
    q='M'+' L'.join(f'{x+a},{y+b}' for a,b in O)+' Z';nf+=' '+q
    w+=f'\n<path id="wall-{85+k}" class="rm-s-wall" data-layer="walls" data-hole="1" d="{q}"/>'
assert not re.search(r'"wall-8[567]"',s)
s=s.replace(f,nf);m=d('floor-1');e=m.group(0).rstrip('\n');s=s.replace(e,e+w)
open(p,'w').write(s)
