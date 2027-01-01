import re
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('L1184,819 L1267,819"/>','L1184,819 L1267,819 L1293,819"/>'.replace('L1267,819 ',''))
r('d="M1165,1325 L1165,1248','d="M1139,1325 L1165,1325 L1165,1248')
r('L1267,1229 L1267,1357"','L1267,1229 L1267,1363 L1293,1363"')
r('L1293,1203 L1293,1357"','L1293,1203 L1293,1363"')
r('d="M1267,1357 L1267,1453','d="M1267,1363 L1267,1453')
r('d="M1293,1357 L1293,1427','d="M1293,1363 L1293,1427')
a='<path id="wall-411"'
r(a,'<path id="wall-417" class="rm-s-wall_built" data-layer="walls" d="M1293,691 L1293,717"/>\n'+a)
for i in '123': s,n=re.subn(r'<path id="ledge-%s"[^>]*/>\n'%i,'',s); assert n==1
open(p,'w').write(s)
