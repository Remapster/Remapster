import re
p='out/drawing.svg'; s=open(p).read()
for i in ('wall-t500c8','wall-tc9ea4'):
    a=f'<path id="{i}" data-layer="walls" class="rm-s-wall" d='
    assert s.count(a)==1; s=s.replace(a,a[:-2]+'data-pit="1" d=')
for i in (101,102,103,104):
    m=re.search(rf'<path id="wall-{i}" [^>]*? d="([^"]+)"/>\n',s)
    d=m.group(1); s=s.replace(m.group(0),'')
    assert s.count(' '+d)==1,i
    s=s.replace(' '+d,'')
a='<path id="wall-18" '
new=''.join(f'<path id="wall-{n}" data-layer="walls" class="rm-s-wall_built" d="{d}"/>\n' for n,d in ((23,'M1075,992 L1083,992'),(24,'M1093,992 L1100,992')))
assert s.count(a)==1 and 'id="wall-23"' not in s
s=s.replace(a,new+a)
open(p,'w').write(s)
