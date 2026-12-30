import re
p='out/drawing.svg'; s=open(p).read()
for i in ('wall-tfadc4','wall-ta10bd','wall-t6cbbf','wall-t9ee41','wall-t5e7ea'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
for a in ('M1117,714 ','M1101,653 ','M1235,653 ','M1101,787 ','M1235,787 '):
    s,n=re.subn(r' ?'+a+r'[^MZ]*Z','',s); assert n==1,(a,n)
g='<g id="crag-of-mea" data-name="Crag of Mea">\n'
assert s.count(g)==1
s=s.replace(g,g+'<path id="chain-wall-1" class="rm-s-wall" data-layer="walls" d="M1167,591 L1167,639"/>\n')
open(p,'w').write(s)
