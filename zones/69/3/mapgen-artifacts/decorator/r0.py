import re
p='out/decor.svg'; s=open(p).read()
def mv(m):
    return m[1]+re.sub(r'([\d.]+),([\d.]+)',lambda q:'%s,%g'%(q[1],float(q[2])+4),m[2])
s,c=re.subn(r'(id="ice-column\.east"[^>]* d=")([^"]*)',mv,s); assert c==1
new='<use id="one-way.passage-j7" href="#rm-one-way" data-layer="decorations" x="1231.4" y="813.6" width="44.8" height="16" transform="rotate(-90 1249 822)"/>\n'
i=s.rindex('</g>'); s=s[:i]+new+s[i:]
open(p,'w').write(s)
