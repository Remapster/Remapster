import re
p='out/drawing.svg'; s=open(p).read()
for g in ('west-tunnel','arena'):
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1
open(p,'w').write(s)
