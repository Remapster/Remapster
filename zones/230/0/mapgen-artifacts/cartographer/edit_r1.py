import re
p='out/drawing.svg'; s=open(p).read()
assert 'wall-46' not in s and 'wall-47' not in s
m=re.search(r'<g id="victory-square".*?\n</g>',s,re.S)
new=''.join('<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>\n'%x for x in(
 ('wall-46','M1139,928 L1139,935 L1126,947 L1126,960'),
 ('wall-47','M1165,928 L1165,935 L1178,947 L1178,960')))
i=m.end()-4
s=s[:i]+new+s[i:]
open(p,'w').write(s)
