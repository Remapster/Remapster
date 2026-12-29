import re
p='out/drawing.svg'; s=open(p).read()
for i in ('floor-6','floor-7','wall-tdd7a0'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
a=re.search(r'<path id="wall-t6fb37"[^>]* d="([^"]*)"/>\n',s)
b=re.search(r'<path id="wall-tbeb37"[^>]* d="M1137,1088 ([^"]*)"/>\n',s)
s=s.replace(b[0],'<path id="wall-tbeb37" class="rm-s-wall" data-layer="walls" d="%s %s"/>\n'%(a[1],b[1]))
s=s.replace(a[0],'').replace('data-name="West bank"','data-name="West shore"')
open(p,'w').write(s)
