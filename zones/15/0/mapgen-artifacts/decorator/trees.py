"""Swap tree.1 to tree.6 in out/decor.svg to rm-tree-bare-3; feet, size and mirroring are in T."""
import re
T={1:(974,674,.92,0),2:(1006,667,1.06,1),3:(805,894,.95,0),4:(1310,842,.94,0),5:(1352,877,1.07,1),6:(1327,899,.95,0)}
p='out/decor.svg'; s=open(p,newline='').read()
f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
for n,(x,y,k,m) in T.items():
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    new=f'<use id="tree.{n}" data-layer="decorations" href="#rm-tree-bare-3" x="{f(x-19.3*k)}" y="{f(y-83*k)}" width="{f(36*k)}" height="{f(85*k)}"{t}/>'
    s,c=re.subn(rf'<use id="tree\.{n}"[^>]*/>',new,s); assert c==1
open(p,'w',newline='').write(s)
