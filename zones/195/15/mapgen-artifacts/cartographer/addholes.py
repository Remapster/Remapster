import json,re
C=[(928,781),(909,800),(947,800),(736,973),(755,992),(736,1011),(928,1165),(909,1184),(928,1184),(928,992)]
def ring(x,y): return [(x-2,y-4),(x+2,y-4),(x+4,y-2),(x+4,y+2),(x+2,y+4),(x-2,y+4),(x-4,y+2),(x-4,y-2)]
D=lambda c:'M'+' L'.join(f'{a},{b}' for a,b in c)+' Z'
s=open('out/drawing.svg').read()
assert 'data-hole' not in s
paths=[D(ring(*c)) for c in C]
s=re.sub(r'(id="floor-1"[^>]* d="[^"]*)"',lambda m:m[1]+' '+' '.join(paths)+'"',s,count=1)
w='\n'.join(f'<path id="wall-{101+i}" class="rm-s-wall_built" data-layer="walls" data-hole="1" d="{p}"/>' for i,p in enumerate(paths))
s=s.replace('\n</g>\n<g id="east-hall"','\n'+w+'\n</g>\n<g id="east-hall"')
open('out/drawing.svg','w').write(s)
