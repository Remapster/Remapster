import re
p='out/decor.svg'; s=open(p).read()
P={1:(752,930),2:(1106,931),3:(1008,1087),4:(1232,1055),5:(880,1219),6:(1072,1309)}
for n,(X,Y) in P.items():
    s,k=re.subn(rf'(<g id="tower-{n}"[^>]*>\n).*?(</g>)',
      lambda m:f'{m[1]}<use id="tower-{n}-stencil" data-layer="landmarks" href="#rm-tower-beaucedine" x="{X-16.3:.1f}" y="{Y-36}" width="33" height="38"/>\n{m[2]}',s,flags=re.S)
    assert k==1
assert '-foot-' not in s
open(p,'w').write(s)
