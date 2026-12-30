import re
s=open('out/decor.svg').read();f=.9
s,n=re.subn(r'(id="rock-mid-3"[^>]*?) x="[^>]*/>',rf'\1 x="{1048+17.9*(1-f)+.6:.1f}" y="{913+2.3*(1-f)-.4:.1f}" width="{36*f:.1f}" height="{34*f:.1f}"/>',s);assert n==1
open('out/decor.svg','w').write(s)
