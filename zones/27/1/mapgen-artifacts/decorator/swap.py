import re
p='out/decor.svg'; s=open(p).read()
new='<use id="climb-round-hall" data-layer="decorations" href="#rm-two-way" x="756.2" y="767" width="33.6" height="12" transform="rotate(225 773 773)"/>'
s,n=re.subn(r'<path id="rope-ladder"[^>]*/>',new,s); assert n==1
open(p,'w').write(s)
